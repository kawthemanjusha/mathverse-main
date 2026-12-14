"""
MATHVERSE - Full-Stack HTTP Server (Pure Python Standard Library)
Serves both the REST API (/api/*) and the interactive frontend (frontend/*).
Run directly via: python -m backend.server
"""

from __future__ import annotations
import json
import mimetypes
import os
import random
import sys
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse

# Ensure project root is on sys.path when executed as a script
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from backend.ai_tutor import (
    chat_with_math_friend,
    explain_problem,
    generate_problem_video_script,
    get_ai_status,
)
from backend.curriculum_data import (
    BADGES,
    FORMULA_LIBRARY,
    QUESTION_BANK,
    REAL_WORLD_APPLICATIONS,
    THEOREMS,
    get_daily_challenge,
)
from backend.math_engine import (
    analyze_euler_theorem,
    analyze_fermat_theorem,
    analyze_wilson_theorem,
    rsa_toy_demo,
)
from backend.storage import MathVerseStore


FRONTEND_DIR = ROOT_DIR / "frontend"
DATA_DB_PATH = ROOT_DIR / "backend" / "data" / "mathverse_db.json"
ENV_PATH = ROOT_DIR / ".env"


def load_dotenv_file() -> None:
    if not ENV_PATH.exists():
        return
    for raw_line in ENV_PATH.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        key = k.strip()
        val = v.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = val


load_dotenv_file()
STORE = MathVerseStore(DATA_DB_PATH)
QUESTION_MAP = {q["id"]: q for q in QUESTION_BANK}


def _normalize_answer(val: Any) -> str:
    return str(val or "").strip().lower().replace(" ", "")


class MathVerseHandler(BaseHTTPRequestHandler):
    server_version = "MathVerseHTTP/1.0"

    def log_message(self, format: str, *args: Any) -> None:
        # Clean concise logging
        sys.stdout.write(f"[MATHVERSE] {self.address_string()} - {format % args}\n")
        sys.stdout.flush()

    def _send_json(self, status: int, payload: Any) -> None:
        raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(raw)

    def _read_json_body(self) -> dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0") or "0")
        if length <= 0:
            return {}
        if length > 1_000_000:
            raise ValueError("Request payload too large.")
        raw = self.rfile.read(length).decode("utf-8")
        parsed = json.loads(raw) if raw.strip() else {}
        if not isinstance(parsed, dict):
            raise ValueError("JSON body must be an object.")
        return parsed

    def _serve_static(self, rel_path: str) -> None:
        clean = rel_path.lstrip("/") or "index.html"
        target = (FRONTEND_DIR / clean).resolve()
        if not str(target).startswith(str(FRONTEND_DIR.resolve())) or not target.is_file():
            target = FRONTEND_DIR / "index.html"

        mime, _ = mimetypes.guess_type(str(target))
        if target.suffix == ".js":
            mime = "application/javascript; charset=utf-8"
        elif target.suffix == ".css":
            mime = "text/css; charset=utf-8"
        elif target.suffix == ".html":
            mime = "text/html; charset=utf-8"
        elif target.suffix == ".svg":
            mime = "image/svg+xml"
        elif not mime:
            mime = "application/octet-stream"

        data = target.read_bytes()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path
        query = parse_qs(parsed.query)

        try:
            if path == "/api/health":
                self._send_json(HTTPStatus.OK, {
                    "ok": True,
                    "service": "MATHVERSE – Beyond The Numbers",
                    "ai_status": get_ai_status(),
                })
                return

            if path == "/api/curriculum":
                self._send_json(HTTPStatus.OK, {
                    "theorems": THEOREMS,
                    "applications": REAL_WORLD_APPLICATIONS,
                    "formulas": FORMULA_LIBRARY,
                    "badges": BADGES,
                })
                return

            if path == "/api/questions":
                theorem = (query.get("theorem", ["all"])[0]).lower()
                difficulty = (query.get("difficulty", ["all"])[0]).lower()
                student = STORE.get_active_student()
                solved = set(student["solved_ids"])

                items = []
                for q in QUESTION_BANK:
                    if theorem != "all" and q["theorem"] != theorem:
                        continue
                    if difficulty != "all" and q["difficulty"] != difficulty:
                        continue
                    items.append({
                        "id": q["id"],
                        "theorem": q["theorem"],
                        "difficulty": q["difficulty"],
                        "type": q["type"],
                        "prompt": q["prompt"],
                        "options": q.get("options"),
                        "hint": q["hint"],
                        "solved": q["id"] in solved,
                    })
                self._send_json(HTTPStatus.OK, {"questions": items})
                return

            if path == "/api/daily-challenge":
                daily = get_daily_challenge()
                student = STORE.get_active_student()
                completed = daily["date"] in student.get("daily_completed", [])
                self._send_json(HTTPStatus.OK, {
                    "challenge": {
                        "date": daily["date"],
                        "id": daily["id"],
                        "theorem": daily["theorem"],
                        "title": daily["title"],
                        "prompt": daily["prompt"],
                        "xp_reward": daily["xp_reward"],
                        "hint": daily["hint"],
                        "completed": completed,
                    }
                })
                return

            if path == "/api/quiz/generate":
                theorem = (query.get("theorem", ["all"])[0]).lower()
                count = min(max(int(query.get("count", ["5"])[0]), 3), 10)
                pool = [q for q in QUESTION_BANK if theorem == "all" or q["theorem"] == theorem]
                if len(pool) > count:
                    selected = random.sample(pool, count)
                else:
                    selected = list(pool)
                safe_questions = [
                    {
                        "id": q["id"],
                        "theorem": q["theorem"],
                        "difficulty": q["difficulty"],
                        "type": q["type"],
                        "prompt": q["prompt"],
                        "options": q.get("options"),
                    }
                    for q in selected
                ]
                self._send_json(HTTPStatus.OK, {"questions": safe_questions})
                return

            if path == "/api/progress":
                self._send_json(HTTPStatus.OK, {
                    "student": STORE.get_active_student(),
                    "ai_status": get_ai_status(),
                })
                return

            if path == "/api/scoreboard":
                self._send_json(HTTPStatus.OK, {"scoreboard": STORE.get_scoreboard()})
                return

            if path.startswith("/api/"):
                self._send_json(HTTPStatus.NOT_FOUND, {"error": f"Unknown endpoint: {path}"})
                return

            self._serve_static(path)

        except ValueError as exc:
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
        except Exception as exc:
            self._send_json(HTTPStatus.INTERNAL_SERVER_ERROR, {"error": f"Server error: {exc}"})

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path

        try:
            body = self._read_json_body()

            if path == "/api/lab/submit":
                qid = str(body.get("question_id", ""))
                user_ans = body.get("answer", "")
                q = QUESTION_MAP.get(qid)
                if not q:
                    self._send_json(HTTPStatus.NOT_FOUND, {"error": "Question not found."})
                    return
                is_correct = _normalize_answer(user_ans) == _normalize_answer(q["answer"])
                res = STORE.record_lab_attempt(qid, is_correct, q["difficulty"])
                self._send_json(HTTPStatus.OK, {
                    "correct": is_correct,
                    "correct_answer": q["answer"],
                    "steps": q["steps"],
                    "hint": q["hint"],
                    "xp_gained": res["xp_gained"],
                    "newly_unlocked_badges": res["newly_unlocked_badges"],
                    "student": res["student"],
                })
                return

            if path == "/api/daily-challenge/submit":
                user_ans = body.get("answer", "")
                daily = get_daily_challenge()
                is_correct = _normalize_answer(user_ans) == _normalize_answer(daily["answer"])
                res = STORE.record_daily_solve(daily["date"], is_correct, daily["xp_reward"])
                self._send_json(HTTPStatus.OK, {
                    "correct": is_correct,
                    "correct_answer": daily["answer"],
                    "steps": daily["steps"],
                    "xp_gained": res["xp_gained"],
                    "already_completed": res["already_completed"],
                    "newly_unlocked_badges": res["newly_unlocked_badges"],
                    "student": res["student"],
                })
                return

            if path == "/api/quiz/submit":
                answers = body.get("answers", {})
                theorem_filter = str(body.get("theorem", "all"))
                if not isinstance(answers, dict) or not answers:
                    raise ValueError("Please provide answers for the quiz.")
                results = []
                score = 0
                for qid, ans in answers.items():
                    q = QUESTION_MAP.get(qid)
                    if not q:
                        continue
                    ok = _normalize_answer(ans) == _normalize_answer(q["answer"])
                    if ok:
                        score += 1
                    results.append({
                        "id": qid,
                        "prompt": q["prompt"],
                        "user_answer": ans,
                        "correct_answer": q["answer"],
                        "correct": ok,
                        "steps": q["steps"],
                    })
                res = STORE.record_quiz_result(score, len(results), theorem_filter)
                self._send_json(HTTPStatus.OK, {
                    "score": score,
                    "total": len(results),
                    "percent": res["percent"],
                    "xp_gained": res["xp_gained"],
                    "results": results,
                    "newly_unlocked_badges": res["newly_unlocked_badges"],
                    "student": res["student"],
                })
                return

            if path == "/api/progress/profile":
                student = STORE.set_student_profile(
                    str(body.get("name", "")),
                    str(body.get("avatar", "🚀")),
                )
                self._send_json(HTTPStatus.OK, {"student": student})
                return

            if path == "/api/progress/reset":
                student = STORE.reset_active_progress()
                self._send_json(HTTPStatus.OK, {"student": student})
                return

            if path == "/api/math/euler":
                a = int(body.get("a", 3))
                n = int(body.get("n", 10))
                exp = body.get("exp")
                exp_int = int(exp) if exp not in (None, "") else None
                self._send_json(HTTPStatus.OK, analyze_euler_theorem(a, n, exp_int))
                return

            if path == "/api/math/wilson":
                n = int(body.get("n", 7))
                self._send_json(HTTPStatus.OK, analyze_wilson_theorem(n))
                return

            if path == "/api/math/fermat":
                a = int(body.get("a", 2))
                p = int(body.get("p", 7))
                self._send_json(HTTPStatus.OK, analyze_fermat_theorem(a, p))
                return

            if path == "/api/math/rsa":
                p = int(body.get("p", 3))
                q = int(body.get("q", 11))
                msg = int(body.get("message", 4))
                e = body.get("e")
                e_int = int(e) if e not in (None, "") else None
                self._send_json(HTTPStatus.OK, rsa_toy_demo(p, q, msg, e_int))
                return

            if path == "/api/ai/explain":
                ai_badge = STORE.mark_ai_used()
                result = explain_problem(
                    question_id=body.get("question_id"),
                    custom_prompt=body.get("prompt"),
                    override_key=body.get("api_key"),
                    override_provider=body.get("provider"),
                )
                result["newly_unlocked_badges"] = ai_badge["newly_unlocked_badges"]
                result["student"] = ai_badge["student"]
                self._send_json(HTTPStatus.OK, result)
                return

            if path == "/api/ai/video-script":
                ai_badge = STORE.mark_ai_used()
                result = generate_problem_video_script(
                    question_id=body.get("question_id"),
                    custom_prompt=body.get("prompt"),
                )
                result["newly_unlocked_badges"] = ai_badge["newly_unlocked_badges"]
                result["student"] = ai_badge["student"]
                self._send_json(HTTPStatus.OK, result)
                return

            if path == "/api/ai/chat":
                message = str(body.get("message", "")).strip()
                if not message:
                    raise ValueError("Please enter a message for your AI Math Friend.")
                ai_badge = STORE.mark_ai_used()
                result = chat_with_math_friend(
                    message=message,
                    question_id=body.get("question_id"),
                    history=body.get("history"),
                    override_key=body.get("api_key"),
                    override_provider=body.get("provider"),
                )
                result["newly_unlocked_badges"] = ai_badge["newly_unlocked_badges"]
                result["student"] = ai_badge["student"]
                self._send_json(HTTPStatus.OK, result)
                return

            self._send_json(HTTPStatus.NOT_FOUND, {"error": f"Unknown API endpoint: {path}"})

        except ValueError as exc:
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
        except Exception as exc:
            self._send_json(HTTPStatus.INTERNAL_SERVER_ERROR, {"error": f"Server error: {exc}"})


def create_server(host: str = "127.0.0.1", port: int = 8000) -> ThreadingHTTPServer:
    return ThreadingHTTPServer((host, port), MathVerseHandler)


def main() -> None:
    host = os.environ.get("MATHVERSE_HOST", "127.0.0.1")
    port = int(os.environ.get("MATHVERSE_PORT", os.environ.get("PORT", "8000")))
    server = create_server(host, port)
    print(f"MATHVERSE – Beyond The Numbers running at http://{host}:{port}")
    print(f"AI Tutor Status: {get_ai_status()['label']}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down MATHVERSE server...")
        server.server_close()


if __name__ == "__main__":
    main()
