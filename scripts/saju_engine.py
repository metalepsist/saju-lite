#!/usr/bin/env python3
"""Entry point: ``python3 scripts/saju_engine.py --json '<birth data>'``.

The engine is the ``saju`` package next to this file (standard library only).
It prints the computed Four Pillars chart as JSON.
"""

import sys

# Keep the installed skill folder clean: do not write __pycache__ files next to it.
sys.dont_write_bytecode = True

from pathlib import Path  # noqa: E402

_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))

from saju.cli import main  # noqa: E402

raise SystemExit(main())
