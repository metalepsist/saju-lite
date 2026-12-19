"""Command line interface: ``saju_engine.py --json '<birth data>'``."""

from __future__ import annotations

import argparse
import json
from typing import Any

from .reading import calculate

#: Chart computed when no input is given.
DEMO_INPUT: dict[str, Any] = {
    "name": "Demo",
    "year": 1990,
    "month": 6,
    "day": 15,
    "hour": 14,
    "minute": 30,
    "lat": 37.5665,
    "lng": 126.978,
    "tz": "Asia/Seoul",
    "gender": "female",
}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="saju_engine.py",
        description="Deterministic Four Pillars (BaZi / 사주팔자) engine. Prints the result as JSON.",
    )
    ap.add_argument("--json", metavar="JSON", help="birth data as a JSON string")
    args = ap.parse_args(argv)
    try:
        data = json.loads(args.json) if args.json else dict(DEMO_INPUT)
        result = calculate(data)
    except Exception as e:
        print(json.dumps({"error": f"{type(e).__name__}: {e}"}, indent=2))
        return 1
    print(json.dumps(result, indent=2, default=str))
    return 0
