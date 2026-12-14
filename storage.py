"""
MATHVERSE - Thread-safe Atomic JSON Persistence Layer
Stores student profiles, solved problems, XP, quiz attempts, daily challenges,
badges, and scoreboard rankings without external database dependencies.
"""

from __future__ import annotations
import json
import os
import threading
import time
from pathlib import Path
from typing import Any

from backend.curriculum_data import BADGES, QUESTION_BANK


DEFAULT_SEED_STUDENTS: dict[str, dict[str, Any]] = {
    "maya-star": {
        "id": "maya-star",
        "name": "Maya (Classmate)",
        "avatar": "👧🏽",
        "xp": 280,
        "streak": 5,
        "solved_ids": [
            "q-b-euler-1", "q-b-euler-2", "q-b-wilson-1", "q-b-fermat-1",
            "q-i-euler-1", "q-i-wilson-1", "q-i-fermat-1", "q-a-euler-1",
        ],
        "attempts": 10,
        "correct": 8,
        "daily_completed": [],
        "quiz_history": [{"date": "2026-12-10", "score": 4, "total": 5, "percent": 80}],
        "used_ai": True,
        "badges": ["first-step", "euler-adept", "quiz-master", "ai-curious"],
        "is_npc": True,
    },
    "aarav-spark": {
        "id": "aarav-spark",
        "name": "Aarav (Classmate)",
        "avatar": "👦🏾",
        "xp": 245,
        "streak": 4,
        "solved_ids": [
            "q-b-euler-1", "q-b-wilson-1", "q-b-wilson-2", "q-b-fermat-1",
            "q-b-fermat-2", "q-i-wilson-1", "q-i-fermat-2",
        ],
        "attempts": 9,
        "correct": 7,
        "daily_completed": [],
        "quiz_history": [{"date": "2026-12-11", "score": 4, "total": 5, "percent": 80}],
        "used_ai": True,
        "badges": ["first-step", "wilson-sage", "fermat-flash", "quiz-master"],
        "is_npc": True,
    },
    "leo-prime": {
        "id": "leo-prime",
        "name": "Leo (Challenger)",
        "avatar": "🧑🏻",
        "xp": 165,
        "streak": 2,
        "solved_ids": ["q-b-euler-1", "q-b-fermat-1", "q-i-euler-2", "q-i-fermat-1"],
        "attempts": 6,
        "correct": 4,
        "daily_completed": [],
        "quiz_history": [],
        "used_ai": False,
        "badges": ["first-step"],
        "is_npc": True,
    },
}


class MathVerseStore:
    def __init__(self, db_path: str | Path) -> None:
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.RLock()
        self._data = self._load_or_init()

    def _load_or_init(self) -> dict[str, Any]:
        if self.db_path.exists():
            try:
                raw = self.db_path.read_text(encoding="utf-8")
                parsed = json.loads(raw)
                if isinstance(parsed, dict) and "students" in parsed:
                    return parsed
            except Exception:
                pass

        initial = {
            "active_student_id": "explorer-you",
            "students": {
                "explorer-you": self._new_student("explorer-you", "You (Math Explorer)", "🚀"),
                **DEFAULT_SEED_STUDENTS,
            },
            "chat_logs": {},
        }
        self._save(initial)
        return initial

    def _new_student(self, student_id: str, name: str, avatar: str = "🚀") -> dict[str, Any]:
        return {
            "id": student_id,
            "name": name,
            "avatar": avatar,
            "xp": 0,
            "streak": 0,
            "solved_ids": [],
            "attempts": 0,
            "correct": 0,
            "daily_completed": [],
            "quiz_history": [],
            "used_ai": False,
            "badges": [],
            "is_npc": False,
            "created_at": int(time.time()),
        }

    def _save(self, data: dict[str, Any]) -> None:
        tmp_path = self.db_path.with_suffix(".tmp")
        payload = json.dumps(data, indent=2, ensure_ascii=False)
        tmp_path.write_text(payload, encoding="utf-8")
        os.replace(tmp_path, self.db_path)

    def _evaluate_badges(self, student: dict[str, Any]) -> list[str]:
        solved = set(student["solved_ids"])
        q_map = {q["id"]: q for q in QUESTION_BANK}
        euler_count = sum(1 for qid in solved if q_map.get(qid, {}).get("theorem") == "euler")
        wilson_count = sum(1 for qid in solved if q_map.get(qid, {}).get("theorem") == "wilson")
        fermat_count = sum(1 for qid in solved if q_map.get(qid, {}).get("theorem") == "fermat")

        earned = set(student.get("badges", []))
        if len(solved) >= 1:
            earned.add("first-step")
        if euler_count >= 3:
            earned.add("euler-adept")
        if wilson_count >= 3:
            earned.add("wilson-sage")
        if fermat_count >= 3:
            earned.add("fermat-flash")
        if len(student.get("daily_completed", [])) >= 1:
            earned.add("daily-hero")
        if any(q.get("percent", 0) >= 80 for q in student.get("quiz_history", [])):
            earned.add("quiz-master")
        if student.get("used_ai"):
            earned.add("ai-curious")
        if student.get("xp", 0) >= 300:
            earned.add("mathverse-legend")

        ordered = [b["id"] for b in BADGES if b["id"] in earned]
        student["badges"] = ordered
        return ordered

    def get_active_student(self, student_id: str | None = None) -> dict[str, Any]:
        with self._lock:
            sid = student_id or self._data["active_student_id"]
            if sid not in self._data["students"]:
                sid = "explorer-you"
            student = self._data["students"][sid]
            return self._enrich_student(student)

    def set_student_profile(self, name: str, avatar: str = "🚀") -> dict[str, Any]:
        clean = (name or "").strip()[:32]
        if not clean:
            clean = "You (Math Explorer)"
        with self._lock:
            sid = self._data["active_student_id"]
            student = self._data["students"][sid]
            student["name"] = clean
            if avatar:
                student["avatar"] = avatar[:4]
            self._save(self._data)
            return self._enrich_student(student)

    def _enrich_student(self, student: dict[str, Any]) -> dict[str, Any]:
        solved = set(student["solved_ids"])
        by_theorem = {"euler": {"solved": 0, "total": 0}, "wilson": {"solved": 0, "total": 0}, "fermat": {"solved": 0, "total": 0}}
        by_diff = {"beginner": {"solved": 0, "total": 0}, "intermediate": {"solved": 0, "total": 0}, "advanced": {"solved": 0, "total": 0}, "challenge": {"solved": 0, "total": 0}}

        for q in QUESTION_BANK:
            t = q["theorem"]
            d = q["difficulty"]
            by_theorem[t]["total"] += 1
            by_diff[d]["total"] += 1
            if q["id"] in solved:
                by_theorem[t]["solved"] += 1
                by_diff[d]["solved"] += 1

        attempts = student.get("attempts", 0)
        correct = student.get("correct", 0)
        accuracy = round((correct / attempts) * 100) if attempts > 0 else 0

        badge_set = set(student.get("badges", []))
        badges_full = [{**b, "unlocked": b["id"] in badge_set} for b in BADGES]

        return {
            **student,
            "accuracy": accuracy,
            "total_questions": len(QUESTION_BANK),
            "by_theorem": by_theorem,
            "by_difficulty": by_diff,
            "badges_detail": badges_full,
        }

    def record_lab_attempt(self, question_id: str, is_correct: bool, difficulty: str) -> dict[str, Any]:
        xp_table = {"beginner": 15, "intermediate": 25, "advanced": 40, "challenge": 60}
        with self._lock:
            sid = self._data["active_student_id"]
            student = self._data["students"][sid]
            prev_badges = set(student.get("badges", []))

            student["attempts"] += 1
            xp_gained = 0
            if is_correct:
                student["correct"] += 1
                student["streak"] += 1
                if question_id not in student["solved_ids"]:
                    student["solved_ids"].append(question_id)
                    xp_gained = xp_table.get(difficulty, 20)
                else:
                    xp_gained = 5
                student["xp"] += xp_gained
            else:
                student["streak"] = 0

            new_badges_list = self._evaluate_badges(student)
            unlocked_now = [bid for bid in new_badges_list if bid not in prev_badges]
            self._save(self._data)
            return {
                "xp_gained": xp_gained,
                "newly_unlocked_badges": [b for b in BADGES if b["id"] in unlocked_now],
                "student": self._enrich_student(student),
            }

    def record_daily_solve(self, date_str: str, is_correct: bool, xp_reward: int) -> dict[str, Any]:
        with self._lock:
            sid = self._data["active_student_id"]
            student = self._data["students"][sid]
            prev_badges = set(student.get("badges", []))
            student["attempts"] += 1
            xp_gained = 0
            already_done = date_str in student["daily_completed"]
            if is_correct:
                student["correct"] += 1
                student["streak"] += 1
                if not already_done:
                    student["daily_completed"].append(date_str)
                    xp_gained = xp_reward
                    student["xp"] += xp_gained
            else:
                student["streak"] = 0

            new_badges_list = self._evaluate_badges(student)
            unlocked_now = [bid for bid in new_badges_list if bid not in prev_badges]
            self._save(self._data)
            return {
                "xp_gained": xp_gained,
                "already_completed": already_done,
                "newly_unlocked_badges": [b for b in BADGES if b["id"] in unlocked_now],
                "student": self._enrich_student(student),
            }

    def record_quiz_result(self, score: int, total: int, theorem_filter: str) -> dict[str, Any]:
        percent = round((score / total) * 100) if total > 0 else 0
        xp_gained = score * 20 + (30 if percent >= 80 else 0)
        with self._lock:
            sid = self._data["active_student_id"]
            student = self._data["students"][sid]
            prev_badges = set(student.get("badges", []))
            student["xp"] += xp_gained
            student["quiz_history"].append({
                "timestamp": int(time.time()),
                "score": score,
                "total": total,
                "percent": percent,
                "topic": theorem_filter,
            })
            new_badges_list = self._evaluate_badges(student)
            unlocked_now = [bid for bid in new_badges_list if bid not in prev_badges]
            self._save(self._data)
            return {
                "xp_gained": xp_gained,
                "percent": percent,
                "newly_unlocked_badges": [b for b in BADGES if b["id"] in unlocked_now],
                "student": self._enrich_student(student),
            }

    def mark_ai_used(self) -> dict[str, Any]:
        with self._lock:
            sid = self._data["active_student_id"]
            student = self._data["students"][sid]
            prev_badges = set(student.get("badges", []))
            student["used_ai"] = True
            new_badges_list = self._evaluate_badges(student)
            unlocked_now = [bid for bid in new_badges_list if bid not in prev_badges]
            self._save(self._data)
            return {
                "newly_unlocked_badges": [b for b in BADGES if b["id"] in unlocked_now],
                "student": self._enrich_student(student),
            }

    def get_scoreboard(self) -> list[dict[str, Any]]:
        with self._lock:
            active_id = self._data["active_student_id"]
            rows = []
            for sid, st in self._data["students"].items():
                attempts = st.get("attempts", 0)
                correct = st.get("correct", 0)
                rows.append({
                    "id": sid,
                    "name": st["name"],
                    "avatar": st.get("avatar", "🎓"),
                    "xp": st.get("xp", 0),
                    "streak": st.get("streak", 0),
                    "solved_count": len(st.get("solved_ids", [])),
                    "accuracy": round((correct / attempts) * 100) if attempts > 0 else 0,
                    "badges_count": len(st.get("badges", [])),
                    "is_current_user": sid == active_id,
                    "is_npc": st.get("is_npc", False),
                })
            rows.sort(key=lambda r: (-r["xp"], -r["solved_count"], r["name"]))
            for idx, r in enumerate(rows, start=1):
                r["rank"] = idx
            return rows

    def reset_active_progress(self) -> dict[str, Any]:
        with self._lock:
            sid = self._data["active_student_id"]
            old = self._data["students"][sid]
            self._data["students"][sid] = self._new_student(sid, old["name"], old.get("avatar", "🚀"))
            self._data["chat_logs"][sid] = []
            self._save(self._data)
            return self._enrich_student(self._data["students"][sid])
