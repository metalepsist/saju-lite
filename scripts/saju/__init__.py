"""saju — deterministic Four Pillars (BaZi / 사주팔자) calculations.

Pure standard library (Python 3.10+).

    >>> from saju import calculate
    >>> result = calculate({"year": 1990, "month": 6, "day": 15, "hour": 14,
    ...     "minute": 30, "lng": 126.98, "tz": "Asia/Seoul", "gender": "female"})
    >>> result["bazi"]["day_master"]["han"]
"""

from __future__ import annotations

from . import clock
from .bazi.chart import bazi_chart, tai_sui, ten_god
from .ephemeris import julian_day, sun_longitude
from .inputs import normalize_birth, to_utc
from .reading import calculate

__version__ = "1.0.0"

__all__ = [
    "__version__",
    "bazi_chart",
    "calculate",
    "clock",
    "julian_day",
    "normalize_birth",
    "sun_longitude",
    "tai_sui",
    "ten_god",
    "to_utc",
]
