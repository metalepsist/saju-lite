"""Birth data in, one JSON-ready dict out."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from . import clock
from .bazi.chart import bazi_chart, branch_relations
from .ephemeris import julian_day
from .inputs import BirthData, local_datetime, normalize_birth, to_utc

_INPUT_ECHO = ("name", "year", "month", "day", "hour", "minute", "lat", "lng", "tz", "gender")

_PRECISION_NOTE = (
    "Sun longitude ~1-2 arcmin: year/month pillars can be off only for births within "
    "minutes of a solar-term boundary"
)


def _person(data: BirthData) -> dict[str, Any]:
    """Input echo, time conversion and the BaZi chart of one person."""
    utc, tinfo = to_utc(data)
    jd = julian_day(utc)
    try:
        chart = bazi_chart(jd, local_datetime(data), data.get("gender", "unknown"), data.get("lat", 0.0))
    except Exception as e:
        chart = {"error": repr(e)}
    return {
        "input": {k: data.get(k) for k in _INPUT_ECHO},
        "birth_utc": utc.strftime("%Y-%m-%d %H:%M"),
        "julian_day": round(jd, 5),
        "time_info": tinfo,
        "bazi": chart,
    }


def _branch_pair(me: dict[str, Any], partner: dict[str, Any], pillar: str) -> dict[str, Any]:
    """Relations between the two people's branches of one pillar (year = 띠, day = 일지)."""
    a = me["four_pillars"][pillar]["branch"]
    b = partner["four_pillars"][pillar]["branch"]
    relations = branch_relations(a["han"], b["han"])
    return {
        "me": {"han": a["han"], "animal": a["animal"]},
        "partner": {"han": b["han"], "animal": b["animal"]},
        "same_branch": a["han"] == b["han"],
        "relations": relations,
        "summary": "·".join(r["type"] for r in relations) or "해당 없음",
    }


def _compatibility(me: dict[str, Any], partner: dict[str, Any]) -> dict[str, Any]:
    """띠(년지) and 일지 relations of two charts; an error when either chart failed."""
    if "four_pillars" not in me or "four_pillars" not in partner:
        return {"error": "both charts are needed"}
    return {
        "year_branch": _branch_pair(me, partner, "year"),
        "day_branch": _branch_pair(me, partner, "day"),
        "checked": ["삼합", "육합", "충", "형", "파", "해", "원진"],
    }


def _as_of(data: BirthData) -> datetime:
    """The reference "today": ``as_of`` (YYYY-MM-DD) if given, else the current time."""
    value = data.get("as_of")
    if isinstance(value, str) and value.strip():
        return datetime.strptime(value.strip()[:10], "%Y-%m-%d").replace(hour=12)
    return clock.now()


def calculate(data: BirthData) -> dict[str, Any]:
    """Compute the BaZi chart, plus the partner's when ``partner`` is given.

    With a partner, ``compatibility`` gives the relations (삼합·육합·충·형·파·해·원진)
    between the two 띠 (year branches) and the two 일지 (day branches).

    ``data`` is normalised in place (see :func:`~saju.inputs.normalize_birth`).
    The clock is pinned for the whole call so every "current" flag (luck
    pillar, current year, Tai Sui) refers to the same day.
    """
    data = normalize_birth(data)
    with clock.frozen(_as_of(data)) as today:
        me = _person(data)
        result: dict[str, Any] = {
            "_meta": {
                "engine": "saju-lite (standard library)",
                "birth_utc": me.pop("birth_utc"),
                "julian_day": me.pop("julian_day"),
                "computed_on": today.strftime("%Y-%m-%d"),
                "precision_note": _PRECISION_NOTE,
            },
            **me,
        }
        partner = data.get("partner")
        if isinstance(partner, dict):
            result["partner"] = _person(partner)
            result["compatibility"] = _compatibility(me["bazi"], result["partner"]["bazi"])
        return result
