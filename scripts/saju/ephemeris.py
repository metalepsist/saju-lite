"""Julian day and the Sun's ecliptic longitude (for the solar terms, 節氣).

The year and month pillars change when the Sun crosses fixed longitudes
(Li Chun at 315°, then every 30°). The Sun's position comes from Paul
Schlyter's low-precision orbital elements: about 1-2 arcminutes, which is
a few minutes of time at a solar-term boundary. Standard library only.

Time arguments are Julian days (UT). ``d`` is days since 2000 Jan 0.0
(JD 2451543.5), Schlyter's epoch.
"""

from __future__ import annotations

import math
from datetime import datetime

_SCHLYTER_EPOCH = 2451543.5  # 2000 Jan 0.0


def julian_day(dt_utc: datetime) -> float:
    """JD (UT) from a naive UTC datetime."""
    y, m = dt_utc.year, dt_utc.month
    d = (
        dt_utc.day
        + dt_utc.hour / 24
        + dt_utc.minute / 1440
        + dt_utc.second / 86400
        + dt_utc.microsecond / 86400e6
    )
    if m <= 2:
        y -= 1
        m += 12
    a = y // 100
    b = 2 - a + a // 4
    return math.floor(365.25 * (y + 4716)) + math.floor(30.6001 * (m + 1)) + d + b - 1524.5


def _norm360(x: float) -> float:
    """Wrap an angle into [0, 360)."""
    return x % 360.0


def _sind(deg: float) -> float:
    return math.sin(math.radians(deg))


def _cosd(deg: float) -> float:
    return math.cos(math.radians(deg))


def _kepler(M_deg: float, e: float) -> float:
    """Solve Kepler's equation E - e·sin E = M (Newton, in radians); degrees in/out."""
    M = math.radians(_norm360(M_deg))
    E = M + e * math.sin(M) * (1 + e * math.cos(M))
    for _ in range(12):
        dE = (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
        E -= dE
        if abs(dE) < 1e-11:
            break
    return math.degrees(E)


def sun_longitude(jd: float) -> float:
    """Geocentric tropical longitude of the Sun in degrees, [0, 360)."""
    d = jd - _SCHLYTER_EPOCH
    w = 282.9404 + 4.70935e-5 * d
    e = 0.016709 - 1.151e-9 * d
    M = _norm360(356.0470 + 0.9856002585 * d)
    E = _kepler(M, e)
    xv = _cosd(E) - e
    yv = math.sqrt(1 - e * e) * _sind(E)
    v = math.degrees(math.atan2(yv, xv))
    return _norm360(v + w)
