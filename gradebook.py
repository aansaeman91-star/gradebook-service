
# gradebook.py -- the department gradebook service

import datetime
import http.server
import json
import logging
import sys
from collections.abc import Callable
from typing import Any

from errors import ConflictError, NotFoundError, ValidationError
from models import parse_assessment, parse_mark, parse_student
from rules import ensure_weight_fits

logger = logging.getLogger(__name__)

DATA = "gradebook.json"
STATE: dict[str, Any] = {}


def load() -> None:
    global STATE

    try:
        with open(DATA) as f:
            STATE = json.load(f)
    except FileNotFoundError:
        STATE = {"students": {}, "assessments": {}, "marks": []}


def save() -> None:
    with open(DATA, "w") as f:
        json.dump(STATE, f)




def add_assessment(
    state: dict[str, Any],
    assessment: dict[str, Any],
    save_fn: Callable[[], None],
) -> dict[str, Any]:
    """Validate, store and save an assessment."""
    assessment_id = assessment["id"]

    if assessment_id in state["assessments"]:
        raise ConflictError("exists")

    existing_weights = [
        float(item["weight"])
        for item in state["assessments"].values()
    ]

    ensure_weight_fits(
        existing_weights,
        float(assessment["weight"]),
    )

    stored = {
        "id": assessment_id,
        "title": assessment["title"],
        "weight": str(assessment["weight"]),
        "total": str(assessment["total"]),
    }

    state["assessments"][assessment_id] = stored

    try:
        save_fn()

    except OSError:
        del state["assessments"][assessment_id]

        logger.warning(
            "could not save assessment %s; change rolled back",
            assessment_id,
        )

        raise

    return stored




def pct(state: dict[str, Any], sid: str) -> str:
    total = 0.0
    got = 0.0

    for mark in state["marks"]:
        if mark["student"] == sid:
            assessment = state["assessments"].get(mark["assessment"])

            if assessment:
                got = (
                    got
                    + float(mark["score"])
                    * float(assessment["weight"])
                    / float(assessment["total"])
                )
                total = total + float(assessment["weight"])

    if total == 0:
        return "0"

    return str(round(got, 2))



def add_mark(
    state: dict[str, Any],
    mark: dict[str, Any],
    now: Callable[[], str],
    save: Callable[[], None],
) -> None:
    student = mark["student"]
    assessment_id = mark["assessment"]
    score = float(mark["score"])

    if student not in state["students"]:
        raise NotFoundError("no such student")

    if assessment_id not in state["assessments"]:
        raise NotFoundError("no such assessment")

    assessment = state["assessments"][assessment_id]
    total = float(assessment["total"])

    if score < 0:
        raise ValidationError("score: cannot be negative")

    if score > total:
        raise ValidationError("score: cannot be above total")

    # Remove the previous mark for this student and assessment.
    # All checks come first, so a rejected mark leaves no trace.
    state["marks"] = [
        existing
        for existing in state["marks"]
        if not (
            existing["student"] == student
            and existing["assessment"] == assessment_id
        )
    ]

    state["marks"].append(
        {
            "student": student,
            "assessment": assessment_id,
            "score": str(mark["score"]),
            "at": now(),
        }
    )

    save()


class Handler(http.server.BaseHTTPRequestHandler):

    def log_message(self, format: str, *args: object) -> None:
        logger.info("%s - %s", self.address_string(), format % args)

    def _send(self, code: int, obj: Any) -> None:
        body = json.dumps(obj).encode()

        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _error_boundary(
        self,
        operation: Callable[[], tuple[int, Any]],
    ) -> None:
        try:
            status, body = operation()
            self._send(status, body)

        except ValidationError as e:
            self._send(400, {"error": str(e)})

        except NotFoundError as e:
            self._send(404, {"error": str(e)})

        except ConflictError as e:
            self._send(409, {"error": str(e)})

        except Exception:
            logger.exception("unexpected error")
            self._send(500, {"error": "internal error"})

    def do_GET(self) -> None:
        self._error_boundary(self._get)

    def _get(self) -> tuple[int, Any]:
        if self.path == "/students":
            return 200, list(STATE["students"].values())

        if self.path.startswith("/students/"):
            sid = (
                self.path
                .removeprefix("/students/")
                .split("?")[0]
                .rstrip("/")
            )

            if sid not in STATE["students"]:
                raise NotFoundError("not found")

            student = dict(STATE["students"][sid])
            student["percentage"] = pct(STATE, sid)

            return 200, student

        if self.path == "/assessments":
            return 200, list(STATE["assessments"].values())

        if self.path == "/report":
            out = []

            for sid in STATE["students"]:
                out.append(
                    {
                        "id": sid,
                        "name": STATE["students"][sid]["name"],
                        "pct": pct(STATE, sid),
                    }
                )

            return 200, out

        raise NotFoundError("unknown")

    def do_POST(self) -> None:
        self._error_boundary(self._post)

    def _post(self) -> tuple[int, Any]:
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length)

        try:
            d = json.loads(raw)
        except (UnicodeDecodeError, json.JSONDecodeError):
            raise ValidationError("bad json")

        if self.path == "/students":
            student = parse_student(d)

            if student.id in STATE["students"]:
                raise ConflictError("exists")

            STATE["students"][student.id] = {
                "id": student.id,
                "name": student.name,
                "joined": str(datetime.datetime.now(datetime.UTC)),
            }

            save()

            return 200, STATE["students"][student.id]

        if self.path == "/assessments":
            assessment = parse_assessment(d)

            stored = add_assessment(
                STATE,
                {
                    "id": assessment.id,
                    "title": assessment.title,
                    "weight": assessment.weight,
                    "total": assessment.total,
                },
                save,
            )

            return 200, stored

        if self.path == "/marks":
            mark = parse_mark(d)

            add_mark(
                STATE,
                {
                    "student": mark.student,
                    "assessment": mark.assessment,
                    "score": mark.score,
                },
                lambda: str(datetime.datetime.now(datetime.UTC)),
                save,
            )

            logger.info(
                "recorded mark for %s score %s",
                mark.student,
                mark.score,
            )

            return 200, {"ok": True}

        raise NotFoundError("unknown")


def main() -> None:
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000

    load()

    server = http.server.HTTPServer(
        ("127.0.0.1", port),
        Handler,
    )

    print(f"Gradebook running on port {port}")
    server.serve_forever()


if __name__ == "__main__":
    main()
