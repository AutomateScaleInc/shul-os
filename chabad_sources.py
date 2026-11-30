#!/usr/bin/env python3
"""Shul.OS — Official Chabad.org & theshul.eu Source Authority, Chitas Daily Study & Zmanim Hub.

Connects The European Synagogue (theshul.eu — Chabad-Lubavitch of Brussels) directly with
Chabad.org's canonical study portals (Weekly Parshah, Daily Chumash with Rashi, Tehillim,
Tanya, Hayom Yom, Rambam) and Brussels Halachic Zmanim (locationId=86, locationType=1).

Zero external Python dependencies. Works 100% offline for metadata/links and enriches
live synagogue sync whenever connected to Wi-Fi.
"""
from __future__ import annotations

from typing import Any, Dict, List

import ai_engine
import shul_events
import torah_db

# Verified Chabad.org locationId for major cities (default Brussels = 86)
CHABAD_LOCATION_IDS: Dict[str, int] = {
    "brussels": 86,
    "antwerp": 20,
    "jerusalem": 247,
    "tel aviv": 531,
    "london": 291,
    "paris": 399,
    "new york": 370,
    "miami": 331,
    "los angeles": 294,
}


def resolve_chabad_location_id(cfg: Dict[str, Any] = None) -> int:
    cfg = cfg or ai_engine.load_config()
    explicit = cfg.get("chabad_location_id")
    if explicit:
        try:
            return int(explicit)
        except Exception:
            pass
    city = str((cfg.get("location") or {}).get("city") or "Brussels").lower()
    for key, loc_id in CHABAD_LOCATION_IDS.items():
        if key in city:
            return loc_id
    return 86  # Brussels, Belgium


def get_chabad_and_shul_sources(parasha_name: str = "") -> Dict[str, Any]:
    """Return canonical Chabad.org + theshul.eu study links, Chitas tracks, Zmanim URLs & provenance standard."""
    cfg = ai_engine.load_config()
    shul_web = (cfg.get("shul_website") or shul_events.SHUL_INFO.get("website") or "https://www.theshul.eu").strip().rstrip("/")
    syn_name = (cfg.get("synagogue_name") or shul_events.SHUL_INFO.get("name") or "The European Synagogue").strip()
    rabbi_name = (cfg.get("rabbi_name") or shul_events.SHUL_INFO.get("rabbi") or "Rabbi Michoel Rosenblum").strip()
    city = str((cfg.get("location") or {}).get("city") or "Brussels, Belgium")
    loc_id = resolve_chabad_location_id(cfg)

    if not parasha_name:
        try:
            p = torah_db.get_weekly_parasha()
            parasha_name = p.get("en_name") or ""
        except Exception:
            parasha_name = ""

    zmanim_url = f"https://www.chabad.org/calendar/zmanim_cdo/locationId/{loc_id}/locationType/1/jewish/Halachic-Times.htm"
    candles_url = f"https://www.chabad.org/calendar/candlelighting_cdo/locationId/{loc_id}/locationType/1/jewish/Candle-Lighting.htm"

    chitas_tracks: List[Dict[str, str]] = [
        {
            "id": "chumash",
            "title": "Chumash with Rashi",
            "he": "חומש עם רש\"י",
            "source": "Chabad.org · Chitas",
            "url": "https://www.chabad.org/dailystudy/torahreading.asp",
            "shul_url": f"{shul_web}/dailystudy/torahreading.asp",
        },
        {
            "id": "tehillim",
            "title": "Daily Tehillim (Psalms)",
            "he": "תהלים יומי",
            "source": "Chabad.org · Chitas",
            "url": "https://www.chabad.org/dailystudy/tehillim.asp",
            "shul_url": f"{shul_web}/dailystudy/tehillim.asp",
        },
        {
            "id": "tanya",
            "title": "Daily Tanya (Alter Rebbe)",
            "he": "תניא יומי",
            "source": "Chabad.org · Chitas",
            "url": "https://www.chabad.org/dailystudy/tanya.asp",
            "shul_url": f"{shul_web}/dailystudy/tanya.asp",
        },
        {
            "id": "hayomyom",
            "title": "Hayom Yom",
            "he": "היום יום",
            "source": "Chabad.org · Rebbe",
            "url": "https://www.chabad.org/dailystudy/hayomyom.asp",
            "shul_url": f"{shul_web}/dailystudy/hayomyom.asp",
        },
        {
            "id": "rambam",
            "title": "Daily Rambam (Mishneh Torah)",
            "he": "רמב\"ם יומי",
            "source": "Chabad.org · Daily Study",
            "url": "https://www.chabad.org/dailystudy/rambam.asp",
            "shul_url": f"{shul_web}/dailystudy/rambam.asp",
        },
    ]

    return {
        "enabled": bool(cfg.get("chabad_org_enabled", True)),
        "authority_mode": str(cfg.get("source_authority_mode") or "chabad_orthodox"),
        "primary_badge": "Sourced via Chabad.org & theshul.eu",
        "synagogue_name": syn_name,
        "rabbi_name": rabbi_name,
        "city": city,
        "chabad_location_id": loc_id,
        "parasha_name": parasha_name,
        "portals": {
            "shul_home": shul_web,
            "shul_calendar": f"{shul_web}/calendar",
            "shul_donate": f"{shul_web}/donate",
            "shul_parshah": f"{shul_web}/parshah",
            "shul_dailystudy": f"{shul_web}/dailystudy",
            "chabad_home": "https://www.chabad.org/",
            "chabad_parshah": "https://www.chabad.org/parshah/default_cdo/jewish/Torah-Portion.htm",
            "chabad_dailystudy": "https://www.chabad.org/dailystudy/default_cdo/jewish/Daily-Study.htm",
            "chabad_zmanim": zmanim_url,
            "chabad_candles": candles_url,
            "chabad_library": "https://www.chabad.org/library/default_cdo/jewish/Judaism.htm",
            "chabad_rss_directory": "https://www.chabad.org/tools/rss/default.htm",
        },
        "chitas_tracks": chitas_tracks,
        "provenance_summary": (
            f"Connected to {shul_web} (Chabad-Lubavitch European Synagogue CMS, powered by Chabad.org) "
            f"and Chabad.org (Brussels locationId={loc_id}). Offline study runs strictly on verified Masoretic Hebrew Tanakh "
            f"and classical Orthodox Rishonim/Acharonim (Rashi, Ramban, Or HaChaim, Ibn Ezra, Sforno, Rashbam, Kli Yakar, Chizkuni, Midrash Rabbah)."
        ),
    }


def format_ai_authority_preamble(cfg: Dict[str, Any] = None) -> str:
    """Concise Orthodox Chabad.org / theshul.eu grounding instruction embedded in every AI prompt."""
    cfg = cfg or ai_engine.load_config()
    if not cfg.get("chabad_org_enabled", True):
        return ""
    shul_web = (cfg.get("shul_website") or "https://www.theshul.eu").strip()
    rabbi = (cfg.get("rabbi_name") or "Rabbi Michoel Rosenblum").strip()
    return (
        f"\nSYNAGOGUE SOURCE AUTHORITY (CHABAD.ORG & {shul_web}): "
        f"You serve an Orthodox Chabad-Lubavitch synagogue community ({shul_web}, connected to Chabad.org, led by {rabbi}). "
        f"Ground all Torah teachings strictly in the Masoretic Tanakh and classical Orthodox Jewish authorities "
        f"(Rashi, Ramban, Or HaChaim, Rambam, Talmud Bavli, Midrash Rabbah, Shulchan Aruch, and Chassidic wisdom / Tanya). "
        f"Never present non-Orthodox or speculative academic theories as Jewish law. "
        f"For practical Halachic rulings or live synagogue programs, refer readers to {rabbi} ({shul_web}) and Chabad.org.\n"
    )
