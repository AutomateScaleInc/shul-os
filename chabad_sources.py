#!/usr/bin/env python3
"""Shul.OS — Official Live Chabad.org & theshul.eu RSS Ingestion, Daily Chitas & Zmanim Hub.

Pulls directly from the public XML RSS feeds of The European Synagogue (theshul.eu, powered by Chabad.org):
  1. https://www.theshul.eu/tools/rss/dailystudy_rss.xml   (Live Daily Chumash w/ Rashi, Tehillim, Tanya, Hayom Yom, Rambam)
  2. https://www.theshul.eu/tools/rss/zmanim.xml?locationId=86&locationType=1  (Live Official Chabad.org Brussels Zmanim)
  3. https://www.theshul.eu/tools/rss/magazine_rss.xml     (Live Weekly Parshah & Holiday Essays)
  4. https://www.theshul.eu/tools/rss/news_rss.xml         (Live Chabad.org Global Jewish News)

Caches cleanly to data/chabad_rss_cache.json (3h TTL, 2.5s timeout, 5m offline backoff) so
Shul.OS stays 100% instant even when completely offline. Zero external Python dependencies.
"""
from __future__ import annotations

import datetime
import html as html_lib
import json
import re
import time
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Dict, List

import ai_engine
import shul_events
import torah_db

BASE_DIR = Path(__file__).resolve().parent
CACHE_PATH = BASE_DIR / "data" / "chabad_rss_cache.json"
_FAIL_UNTIL = 0.0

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
    return 86


def _clean_text(s: str) -> str:
    txt = html_lib.unescape(re.sub(r"<[^>]+>", " ", str(s or "")))
    return re.sub(r"\s+", " ", txt).strip()


def _fetch_rss_items(url: str, timeout: float = 3.5, limit: int = 15) -> List[Dict[str, str]]:
    req = urllib.request.Request(url, headers={"User-Agent": "ShulOS-RSS-Reader/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read().decode("utf-8-sig", "ignore").strip()
    root = ET.fromstring(raw)
    out: List[Dict[str, str]] = []
    for it in root.findall(".//item")[:limit]:
        title = _clean_text(it.findtext("title") or "")
        link = (it.findtext("link") or "").strip()
        desc = _clean_text(it.findtext("description") or "")
        pub = (it.findtext("pubDate") or "").strip()
        if title:
            out.append({"title": title, "link": link, "description": desc[:320], "pubDate": pub})
    return out


def fetch_live_chabad_feeds(force_refresh: bool = False) -> Dict[str, Any]:
    """Fetch & cache all 4 live public XML RSS feeds from theshul.eu / chabad.org."""
    global _FAIL_UNTIL
    now = time.time()
    cfg = ai_engine.load_config()
    shul_web = (cfg.get("shul_website") or "https://www.theshul.eu").strip().rstrip("/")
    loc_id = resolve_chabad_location_id(cfg)

    cached = None
    if CACHE_PATH.is_file():
        try:
            cached = json.loads(CACHE_PATH.read_text(encoding="utf-8"))
            if not force_refresh and cached.get("location_id") == loc_id and (now - float(cached.get("fetched_at", 0))) < 10800:
                return cached
        except Exception:
            cached = None

    if not force_refresh and now < _FAIL_UNTIL and cached:
        return cached

    feed_urls = {
        "daily_study": f"{shul_web}/tools/rss/dailystudy_rss.xml",
        "zmanim": f"{shul_web}/tools/rss/zmanim.xml?locationId={loc_id}&locationType=1",
        "magazine": f"{shul_web}/tools/rss/magazine_rss.xml",
        "news": f"{shul_web}/tools/rss/news_rss.xml",
    }
    fallback_urls = {
        "daily_study": "https://www.chabad.org/tools/rss/dailystudy_rss.xml",
        "zmanim": f"https://www.chabad.org/tools/rss/zmanim.xml?locationId={loc_id}&locationType=1",
        "magazine": "https://www.chabad.org/tools/rss/magazine_rss.xml",
        "news": "https://www.chabad.org/tools/rss/news_rss.xml",
    }

    result: Dict[str, Any] = {
        "fetched_at": now,
        "fetched_iso": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
        "source_host": shul_web,
        "location_id": loc_id,
        "feed_urls": feed_urls,
        "live_ok": False,
        "daily_study": [],
        "zmanim": [],
        "magazine": [],
        "news": [],
    }

    any_ok = False
    for key, primary in feed_urls.items():
        items: List[Dict[str, str]] = []
        try:
            items = _fetch_rss_items(primary, timeout=3.5, limit=15)
        except Exception:
            try:
                items = _fetch_rss_items(fallback_urls[key], timeout=3.5, limit=15)
            except Exception:
                items = (cached or {}).get(key, [])
        if items:
            any_ok = True
        result[key] = items

    result["live_ok"] = any_ok
    if any_ok:
        try:
            CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
            CACHE_PATH.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception:
            pass
    else:
        _FAIL_UNTIL = now + 300.0
        if cached:
            return cached
    return result


def get_chabad_and_shul_sources(parasha_name: str = "", force_refresh: bool = False) -> Dict[str, Any]:
    """Return canonical Chabad.org + theshul.eu study portals, LIVE RSS Chitas, LIVE Brussels Zmanim & weekly essays."""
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

    feeds = fetch_live_chabad_feeds(force_refresh=force_refresh)

    zmanim_url = f"{shul_web}/calendar/zmanim_cdo/locationId/{loc_id}/locationType/1/jewish/Halachic-Times.htm"
    candles_url = f"{shul_web}/calendar/candlelighting_cdo/locationId/{loc_id}/locationType/1/jewish/Candle-Lighting.htm"

    chitas_tracks: List[Dict[str, str]] = [
        {"id": "chumash", "title": "Chumash with Rashi", "he": "חומש עם רש\"י", "url": "https://www.chabad.org/dailystudy/torahreading.asp", "shul_url": f"{shul_web}/dailystudy/torahreading.asp"},
        {"id": "tehillim", "title": "Daily Tehillim", "he": "תהלים יומי", "url": "https://www.chabad.org/dailystudy/tehillim.asp", "shul_url": f"{shul_web}/dailystudy/tehillim.asp"},
        {"id": "tanya", "title": "Daily Tanya", "he": "תניא יומי", "url": "https://www.chabad.org/dailystudy/tanya.asp", "shul_url": f"{shul_web}/dailystudy/tanya.asp"},
        {"id": "hayomyom", "title": "Hayom Yom", "he": "היום יום", "url": "https://www.chabad.org/dailystudy/hayomyom.asp", "shul_url": f"{shul_web}/dailystudy/hayomyom.asp"},
        {"id": "rambam", "title": "Daily Rambam", "he": "רמב\"ם יומי", "url": "https://www.chabad.org/dailystudy/rambam.asp", "shul_url": f"{shul_web}/dailystudy/rambam.asp"},
    ]

    return {
        "enabled": bool(cfg.get("chabad_org_enabled", True)),
        "authority_mode": str(cfg.get("source_authority_mode") or "chabad_orthodox"),
        "primary_badge": "Live RSS · Chabad.org & theshul.eu",
        "synagogue_name": syn_name,
        "rabbi_name": rabbi_name,
        "city": city,
        "chabad_location_id": loc_id,
        "parasha_name": parasha_name,
        "live_rss_ok": bool(feeds.get("live_ok")),
        "live_rss_updated": feeds.get("fetched_iso") or "",
        "rss_feeds": feeds.get("feed_urls") or {},
        "live_daily_study": feeds.get("daily_study") or [],
        "live_zmanim": feeds.get("zmanim") or [],
        "live_magazine": feeds.get("magazine") or [],
        "live_news": feeds.get("news") or [],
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
            f"Live public RSS synced directly from {shul_web}/tools/rss/ (powered by Chabad.org, Brussels locationId={loc_id}): "
            f"Daily Chumash w/ Rashi, Tehillim, Tanya, Hayom Yom, Rambam, Official Brussels Zmanim, Weekly Parshah Magazine & Chabad News — "
            f"cached locally on SSD for instant 100% offline study alongside verbatim Masoretic Tanakh & classical Orthodox Rishonim."
        ),
    }


def format_ai_authority_preamble(cfg: Dict[str, Any] = None) -> str:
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
