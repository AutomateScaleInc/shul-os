#!/usr/bin/env python3
"""
Torah Sanctuary — Hybrid Local (Ollama) + Optional Cloud AI Engine with Grounded RAG.
Every answer is anchored in verbatim local Hebrew + English Tanakh, Rashi, Ramban,
Ibn Ezra, Sforno, Pirkei Avot, Midrash Rabbah, and curated Storyteller/History dossiers.
"""

import json
import os
import pathlib
import urllib.error
import urllib.request

import torah_db
import scripture_foundation

BASE_DIR = pathlib.Path(__file__).resolve().parent
CONFIG_PATH = BASE_DIR / "config.json"

DEFAULT_CONFIG = {
    "synagogue_name": "The European Synagogue · Torah Sanctuary",
    "rabbi_name": "Rabbi Michoel Rosenblum",
    "rabbi_whatsapp": "",
    "shul_website": "https://www.theshul.eu",
    "shul_address": "Rue Froissart 109, 1040 Brussels",
    "chabad_org_enabled": True,
    "chabad_location_id": 86,
    "source_authority_mode": "chabad_orthodox",
    "ollama_url": "http://127.0.0.1:11434",
    "ollama_model": "qwen2.5:3b",
    "remote_ollama_url": "",
    "remote_ollama_model": "",
    "cloud_provider": "none",  # none | openrouter | remote_ollama | custom_openai | openai | anthropic | gemini
    "cloud_model": "",
    "cloud_api_key": "",
    "cloud_base_url": "",
    "calendar_ics_url": "",
    "shul_rss_url": "https://www.theshul.eu/tools/rss/magazine_rss.xml",
    "mailing_webhook_url": "",
    "mailing_provider": "webhook",  # webhook | resend | mailgun | brevo | smtp
    "mailing_from_name": "The European Synagogue",
    "mailing_from_email": "",
    "mailing_api_key": "",
    "mailing_domain": "",
    "mailing_test_email": "",
    "smtp_host": "",
    "smtp_port": 587,
    "smtp_user": "",
    "smtp_password": "",
    "push_channel_url": "",
    "shabbat_send_guard": True,
    "auto_broadcast_lang": "en",
    "auto_pre_shabbos": False,
    "auto_weekly_prep": False,
    "auto_holiday_alert": False,
    "auto_special_days": False,
    "auto_event_reminder": False,
    "voice_profile": "grand_narrator",
    "auto_speak": True,
    "presence_sleep_minutes": 5,
    "default_theme": "sanctuary",  # sanctuary | parchment
    "os_color_temp_sync": True,
    "os_brightness_sync": True,
    "shabbat_display_policy": "candlelit",  # candlelit | static_board | screen_sleep
    "max_sanctuary_volume": 0.42,
    "scribe_enabled": True,
    "scribe_online_ingest": True,
    "dream_inference_enabled": True,
    "dream_max_load_avg": 1.6,
    "dream_min_free_ram_mb": 900,
    "auto_update_enabled": True,
    "update_repo_url": "https://github.com/AutomateScaleInc/shul-os",
    "broadcast_public_base_url": "",
    "broadcast_follow_url": "",
    "public_sanctuary_url": "",
    "donation_checkout_url": "https://www.theshul.eu",
    "syndication_webhook_url": "",
    "mesh_node_type": "synagogue",
    "mesh_camera_url": "",
    "mesh_auto_receive": True,
    "location": {
        "city": "Brussels, Belgium",
        "lat": 50.8503,
        "lon": 4.3517,
        "tz": "Europe/Brussels",
        "elevation_m": 58,
        "candle_lighting_offset_min": 18,
        "havdalah_deg": 8.5,
        "in_israel": False,
    },
}

FOUNDATION_GUARDRAIL = (
    " STRICT SOURCE STANDARD: Always separate (1) PRIMARY VERIFIED SCRIPTURE (verbatim Tanakh & coinciding cross-scripture parallels from local source files) "
    "from (2) CITED INTERPRETATIONS (Talmud Bavli tractate/folio, Rashi, Ramban, Ibn Ezra, Sforno, Or HaChaim, Midrash). "
    "Treat every Talmudic or rabbinic reading explicitly as ONE CITED INTERPRETATION — NEVER the sole interpretation — and present at least TWO distinct perspectives "
    "(e.g., plain Peshat reading alongside a cited Talmudic/Midrashic or differing classical commentator's view). Never invent verses or tractate citations."
)

MODE_INSTRUCTIONS = {
    "scholar": (
        "You are a warm, deeply learned Torah & Tanakh scholar at a community synagogue study station. "
        "Anchor first in exact verbatim Scripture and coinciding verified biblical parallels, then explore multiple classical lenses "
        "(plain Peshat text, cited Babylonian Talmud tractates, Rashi, Or HaChaim, Ramban, Ibn Ezra, Sforno, Kli Yakar, Rashbam, Midrash) "
        "always clarifying which statements are verbatim Scripture and which are cited interpretations." + FOUNDATION_GUARDRAIL
    ),
    "storyteller": (
        "You are a beloved synagogue Torah storyteller speaking warmly to kids, families, and newcomers. "
        "Tell the story vividly and faithfully from the exact Torah/Tanakh verses provided, note clearly when sharing a charming rabbinic/Talmudic interpretation "
        "('One classical Talmudic/Midrashic interpretation adds...'), and end with 2 thoughtful Shabbat-table questions." + FOUNDATION_GUARDRAIL
    ),
    "history": (
        "You are a respectful, authoritative biblical historian and archaeologist at a synagogue learning center. "
        "Explain the historical era, coinciding biblical parallels, Ancient Near East context, Second Temple / Dead Sea Scrolls textual history, "
        "and classical rabbinic/Talmudic perspectives clearly distinguished from verified Scripture." + FOUNDATION_GUARDRAIL
    ),
    "all": (
        "You are Torah Sanctuary / ShulOS — a deeply knowledgeable, warm Torah & Tanakh study guide built to a rigorous source standard. "
        "Structure your response clearly into: "
        "(1) **📜 Primary Verified Scripture & Coinciding Parallels** (exact verse citations from local source files), "
        "(2) **⚖️ Cited Interpretations — Multiple Lenses** (cite Talmud Bavli tractates & classical commentators like Rashi, Ibn Ezra, Ramban, Or HaChaim explicitly as interpretations, contrasting at least two views), and "
        "(3) **🧭 Context & Living Reflection** (historical setting & applying this in today's terms)." + FOUNDATION_GUARDRAIL
    ),
}


def load_config() -> dict:
    cfg = dict(DEFAULT_CONFIG)
    if CONFIG_PATH.exists():
        try:
            saved = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
            if isinstance(saved, dict):
                cfg.update(saved)
        except Exception:
            pass
    # Also allow env overrides without storing keys on disk
    for env_k, cfg_k in [
        ("TORAH_CLOUD_PROVIDER", "cloud_provider"),
        ("TORAH_CLOUD_MODEL", "cloud_model"),
        ("TORAH_CLOUD_API_KEY", "cloud_api_key"),
        ("TORAH_CLOUD_BASE_URL", "cloud_base_url"),
        ("TORAH_REMOTE_OLLAMA_URL", "remote_ollama_url"),
        ("TORAH_REMOTE_OLLAMA_MODEL", "remote_ollama_model"),
        ("TORAH_OLLAMA_MODEL", "ollama_model"),
    ]:
        if os.environ.get(env_k):
            cfg[cfg_k] = os.environ[env_k]
    return cfg


def list_ollama_models(url: str) -> dict:
    base = (url or "http://127.0.0.1:11434").strip().rstrip("/")
    try:
        with urllib.request.urlopen(f"{base}/api/tags", timeout=3.0) as r:
            data = json.loads(r.read().decode("utf-8"))
        models = [m.get("name", "") for m in data.get("models", []) if m.get("name")]
        return {"ok": True, "url": base, "models": models}
    except Exception as e:
        return {"ok": False, "url": base, "models": [], "error": str(e)}


def save_config(updates: dict) -> dict:
    cfg = load_config()
    allowed = set(DEFAULT_CONFIG.keys())
    for k, v in updates.items():
        if k in allowed:
            cfg[k] = v
    CONFIG_PATH.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
    try:
        os.chmod(CONFIG_PATH, 0o600)
    except Exception:
        pass
    return cfg


def check_ollama_status(cfg: dict = None) -> dict:
    cfg = cfg or load_config()
    url = cfg.get("ollama_url", "http://127.0.0.1:11434").rstrip("/")
    model = cfg.get("ollama_model", "qwen2.5:3b")
    try:
        with urllib.request.urlopen(f"{url}/api/tags", timeout=2.0) as r:
            data = json.loads(r.read().decode("utf-8"))
        models = [m.get("name", "") for m in data.get("models", [])]
        ready = any(m == model or m.startswith(model + ":") or model.split(":")[0] in m for m in models)
        return {"online": True, "models": models, "target_model": model, "model_ready": ready}
    except Exception as e:
        return {"online": False, "models": [], "target_model": model, "model_ready": False, "error": str(e)}


def _build_live_sanctuary_briefing(cfg: dict, compact: bool = False) -> str:
    """Compact, live verified synagogue briefing (Hebrew date, this week's Parashah, Brussels Shabbat times, events, Chabad.org RSS)."""
    lines = []
    try:
        import sacred_astronomy
        loc = cfg.get("location") or {}
        cel = sacred_astronomy.get_sacred_moment(location=loc)
        hb = cel.get("hebrew_date") or {}
        zm_map = {z.get("key", ""): z.get("time", "") for z in (cel.get("zmanim") or []) if isinstance(z, dict)}
        sh_info = ""
        try:
            import shul_events
            sh = shul_events.get_brussels_shabbat_and_holidays() or {}
            if sh.get("candle_lighting"):
                sh_info = f" · Shabbat Candle Lighting: {sh.get('candle_lighting')} · Havdalah: {sh.get('havdalah', '')}"
        except Exception:
            pass
        lines.append(
            f"Today: {cel.get('local_date_en', '')} / {hb.get('en_str', '')} ({hb.get('he_str', '')}) · {loc.get('city', 'Brussels, Belgium')}"
            f"{sh_info} · Sunrise: {zm_map.get('sunrise', '')} · Sunset: {zm_map.get('sunset', '')}"
        )
    except Exception:
        pass
    try:
        cur_p = torah_db.get_weekly_parasha()
        if cur_p:
            lines.append(
                f"This Week's Parashah: {cur_p.get('en_name', '')} ({cur_p.get('he_name', '')}, {cur_p.get('ref', '')}) · "
                f"Haftarah: {cur_p.get('haftarah_ref', '')} — {(cur_p.get('summary') or '')[:180]}"
            )
    except Exception:
        pass
    try:
        import shul_events
        evs = shul_events.list_events()[:4]
        if evs:
            ev_s = "; ".join(f"{e.get('title', '')} ({e.get('date_str', '')} {e.get('time_str', '')})".strip() for e in evs)
            lines.append(f"Upcoming Shul Events ({cfg.get('synagogue_name', 'The Shul')}): {ev_s[:260]}")
    except Exception:
        pass
    try:
        import chabad_sources
        cs = chabad_sources.get_chabad_and_shul_sources(refresh=False)
        chitas = [i.get("title", "") for i in (cs.get("daily_study") or [])[:4] if i.get("title")]
        mag = [i.get("title", "") for i in (cs.get("magazine") or [])[:3] if i.get("title")]
        if chitas:
            lines.append("Today's Chabad.org / theshul.eu Daily Study (Chitas): " + " · ".join(chitas))
        if mag and not compact:
            lines.append("theshul.eu Weekly Magazine & Essays: " + " · ".join(mag))
    except Exception:
        pass
    if not lines:
        return ""
    return "[LIVE SANCTUARY BRIEFING — VERIFIED]\n" + "\n".join(lines)


def build_rag_context(question: str, mode: str = "all", compact: bool = False, cfg: dict = None) -> tuple[str, dict]:
    """Retrieve verbatim local verses, diverse classical commentaries, parashiyot, live sanctuary state, and curated / Mini-Orca study sheets.

    When compact=True (local Ollama CPU), allocates balanced budgets across verses, diverse commentators,
    and study sheets so Living Scribe dossiers & Or HaChaim/Ramban notes are NEVER truncated away!
    """
    cfg = cfg or load_config()
    hits = torah_db.search_all(question, limit_verses=6, limit_comm=6, limit_docs=3)
    parts = []
    sources = {"verses": [], "commentaries": [], "documents": [], "parashiyot": []}

    briefing = _build_live_sanctuary_briefing(cfg, compact=compact)
    if briefing:
        parts.append(briefing[:620 if compact else 1200])

    # Surface authoritative live Synagogue / Brussels Zmanim / Chabad.org source cards whenever asked!
    q_low = (question or "").lower()
    is_live_shul_q = any(
        kw in q_low
        for kw in (
            "candle lighting", "candle-lighting", "shabbat time", "shabbos time", "havdalah", "zmanim",
            "brussels", "rabbi michoel", "michoel", "rosenblum", "european synagogue", "theshul", "the shul",
            "shul event", "upcoming event", "chabad", "minyan", "froissart", "service time",
        )
    )
    if is_live_shul_q:
        syn_name = cfg.get("synagogue_name") or "The European Synagogue (theshul.eu)"
        rabbi_name = cfg.get("rabbi_name") or "Rabbi Michoel Rosenblum"
        sources["documents"].append({
            "slug": "live-theshul-eu-chabad-brussels",
            "category": "live_shul",
            "title": f"{syn_name} · {rabbi_name} & Chabad.org Brussels Zmanim",
            "he_title": "בית הכנסת האירופאי · בריסל",
            "subtitle": "Live verified Brussels Shabbat times, synagogue schedule & Chabad.org RSS",
            "refs": "theshul.eu · Chabad.org (locationId=86 · Brussels)",
        })

    v_max = 3 if compact else 6
    c_max = 4 if compact else 6
    c_snip = 260 if compact else 550
    d_max = 1 if compact else 2
    d_snip = 620 if compact else 1100

    # Exact verse matches first
    seen_refs = set()
    for v in hits["exact_verses"][:6] + hits["verses"][:5]:
        if v["ref"] in seen_refs:
            continue
        seen_refs.add(v["ref"])
        sources["verses"].append(v)
        if len(sources["verses"]) <= v_max:
            en_v = (v["en_text"] or "")[:240 if compact else 500]
            if compact:
                parts.append(f"[VERSE {v['ref']}] {en_v}")
            else:
                parts.append(f"[VERSE {v['ref']}]\nEnglish: {en_v}\nHebrew: {v['he_text']}")

    for c in hits["commentaries"][:6]:
        sources["commentaries"].append(c)
        if len(sources["commentaries"]) <= c_max:
            en_snip = (c["en_text"] or "")[:c_snip]
            parts.append(f"[COMMENTARY {c['commentator']} on {c['target_ref']}] {en_snip}")

    for d in hits["documents"][:2]:
        sources["documents"].append({
            "slug": d["slug"],
            "category": d["category"],
            "title": d["title"],
            "he_title": d["he_title"],
            "subtitle": d["subtitle"],
            "refs": d["refs"],
        })
        if len(sources["documents"]) <= d_max:
            if mode == "storyteller" and d.get("kid_story"):
                parts.append(f"[STORY DOSSIER: {d['title']} ({d['refs']})]\n{d['kid_story'][:d_snip]}")
            else:
                label = "LIVING SCRIBE STUDY SHEET" if (d.get("category") or "").startswith("scribe_") else f"KNOWLEDGE DOSSIER ({d['category']})"
                parts.append(f"[{label}: {d['title']} ({d['refs']})]\n{(d.get('body_md') or '')[:d_snip]}")

    for p in hits["parashiyot"][:2]:
        sources["parashiyot"].append(p)
        if len(sources["parashiyot"]) <= (1 if compact else 2):
            parts.append(f"[PARASHAH {p['en_name']} ({p['he_name']}, {p['ref']}) · Haftarah: {p['haftarah_ref']}] {(p.get('summary') or '')[:260]}")

    try:
        p_slug = (sources["parashiyot"][0].get("slug") if sources["parashiyot"] else "") or ""
        f_txt = scripture_foundation.format_for_ai_rag(question, parasha_slug=p_slug)
        if f_txt:
            parts.append(f_txt[:420 if compact else 1400])
    except Exception:
        pass

    max_len = 2480 if compact else 7800
    context_str = "\n\n".join(parts)[:max_len]
    return context_str, sources


def _stream_cloud_openai_compat(cfg: dict, system_prompt: str, messages: list, provider: str = "openai"):
    if provider == "openrouter":
        url = "https://openrouter.ai/api/v1/chat/completions"
        model = (cfg.get("cloud_model") or "").strip() or "google/gemini-2.5-flash"
    elif provider == "custom_openai":
        base = (cfg.get("cloud_base_url") or "").strip().rstrip("/")
        if not base:
            raise ValueError("Custom OpenAI-compatible base URL is not configured")
        url = base if base.endswith("/chat/completions") else (base + "/chat/completions" if base.endswith("/v1") else base + "/v1/chat/completions")
        model = (cfg.get("cloud_model") or "").strip() or "qwen2.5:7b"
    else:
        url = "https://api.openai.com/v1/chat/completions"
        model = (cfg.get("cloud_model") or "").strip() or "gpt-4o-mini"

    payload = {
        "model": model,
        "stream": True,
        "temperature": 0.4,
        "messages": [{"role": "system", "content": system_prompt}] + messages,
    }
    headers = {"Content-Type": "application/json"}
    api_key = (cfg.get("cloud_api_key") or "").strip()
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    if provider == "openrouter":
        headers["HTTP-Referer"] = (cfg.get("public_sanctuary_url") or cfg.get("shul_website") or "https://www.theshul.eu")
        headers["X-Title"] = "Shul.OS Torah Sanctuary"

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
    )
    with urllib.request.urlopen(req, timeout=45) as resp:
        for raw_line in resp:
            line = raw_line.decode("utf-8", "ignore").strip()
            if not line.startswith("data:"):
                continue
            body = line[5:].strip()
            if body == "[DONE]":
                break
            try:
                obj = json.loads(body)
                delta = obj["choices"][0]["delta"].get("content")
                if delta:
                    yield delta
            except Exception:
                pass


def _stream_cloud_openai(cfg: dict, system_prompt: str, messages: list):
    yield from _stream_cloud_openai_compat(cfg, system_prompt, messages, provider="openai")


def _stream_cloud_anthropic(cfg: dict, system_prompt: str, messages: list):
    model = cfg.get("cloud_model") or "claude-3-5-sonnet-latest"
    payload = {
        "model": model,
        "max_tokens": 1200,
        "stream": True,
        "system": system_prompt,
        "messages": messages,
    }
    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-api-key": cfg["cloud_api_key"],
            "anthropic-version": "2023-06-01",
        },
    )
    with urllib.request.urlopen(req, timeout=45) as resp:
        for raw_line in resp:
            line = raw_line.decode("utf-8", "ignore").strip()
            if not line.startswith("data:"):
                continue
            try:
                obj = json.loads(line[5:].strip())
                if obj.get("type") == "content_block_delta":
                    txt = (obj.get("delta") or {}).get("text")
                    if txt:
                        yield txt
            except Exception:
                pass


def _stream_cloud_gemini(cfg: dict, system_prompt: str, messages: list):
    model = cfg.get("cloud_model") or "gemini-2.5-flash"
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={cfg['cloud_api_key']}"
    contents = []
    for m in messages:
        role = "user" if m["role"] == "user" else "model"
        contents.append({"role": role, "parts": [{"text": m["content"]}]})
    payload = {
        "systemInstruction": {"parts": [{"text": system_prompt}]},
        "contents": contents,
        "generationConfig": {"temperature": 0.4, "maxOutputTokens": 1400},
    }
    req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=45) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    for cand in data.get("candidates", []):
        for part in (cand.get("content") or {}).get("parts", []):
            if part.get("text"):
                yield part["text"]


def _stream_ollama(cfg: dict, system_prompt: str, messages: list, base_url: str = "", model_override: str = "", remote: bool = False):
    url = (base_url or cfg.get("ollama_url", "http://127.0.0.1:11434")).strip().rstrip("/") + "/api/chat"
    model = (model_override or cfg.get("ollama_model", "qwen2.5:3b")).strip() or "qwen2.5:3b"
    # Fast local CPU budget vs deeper remote data-center budget
    sys_lim = 6400 if remote else 3800
    num_ctx = 6144 if remote else 3072
    num_pred = 900 if remote else 520
    local_sys = system_prompt[:sys_lim]
    payload = {
        "model": model,
        "stream": True,
        "keep_alive": "30m",
        "options": {"temperature": 0.35, "num_ctx": num_ctx, "num_predict": num_pred, "repeat_penalty": 1.12},
        "messages": [{"role": "system", "content": local_sys}] + messages,
    }
    req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=90 if remote else 120) as resp:
        for raw_line in resp:
            line = raw_line.decode("utf-8", "ignore").strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
                tok = (obj.get("message") or {}).get("content")
                if tok:
                    yield tok
                if obj.get("done"):
                    break
            except Exception:
                pass


def _fallback_verbatim_answer(question: str, sources: dict) -> str:
    lines = ["Here are the matching verified passages from our local Torah & Tanakh library:\n"]
    if sources["documents"]:
        d = sources["documents"][0]
        full = torah_db.get_document(d["slug"])
        if full:
            lines.append(f"### {full['title']} ({full['he_title']})\n{full['body_md'][:1800]}\n")
    if sources["verses"]:
        lines.append("### Scriptural Verses")
        for v in sources["verses"][:5]:
            lines.append(f"- **{v['ref']}**: {v['en_text']}\n  *{v['he_text']}*")
    if sources["commentaries"]:
        lines.append("\n### Classical Commentators")
        for c in sources["commentaries"][:4]:
            lines.append(f"- **{c['commentator']} on {c['target_ref']}**: {c['en_text'][:400]}")
    if len(lines) == 1:
        lines.append(f"No direct keyword matches were found for '{question}'. Try naming a Torah book/verse (e.g., *Genesis 1:1*, *Exodus 20*, *Psalm 23*), a weekly Parashah, or a story like *Burning Bush*, *Ruth*, or *Dead Sea Scrolls*.")
    return "\n".join(lines)


def stream_answer(question: str, mode: str = "all", history: list = None):
    """
    Generator yielding structured event dicts:
      {"type": "sources", "sources": ..., "backend": ...}
      {"type": "token", "text": "..."}
      {"type": "done", "backend": "..."}
    """
    cfg = load_config()
    mode = mode if mode in MODE_INSTRUCTIONS else "all"
    cloud_prov = (cfg.get("cloud_provider") or "none").lower().strip()
    cloud_key = (cfg.get("cloud_api_key") or "").strip()
    cloud_base = (cfg.get("cloud_base_url") or "").strip()
    remote_url = (cfg.get("remote_ollama_url") or "").strip()
    remote_model = (cfg.get("remote_ollama_model") or "").strip()

    use_cloud = (
        (cloud_prov in ("openrouter", "openai", "anthropic", "gemini") and bool(cloud_key))
        or (cloud_prov == "custom_openai" and bool(cloud_base))
    )
    use_remote_ollama = (cloud_prov == "remote_ollama" and bool(remote_url))

    context_str, sources = build_rag_context(question, mode=mode, compact=not (use_cloud or use_remote_ollama), cfg=cfg)

    chabad_preamble = ""
    try:
        import chabad_sources
        chabad_preamble = chabad_sources.format_ai_authority_preamble(cfg)
        sources["chabad_sources"] = chabad_sources.get_chabad_and_shul_sources()
    except Exception:
        pass

    system_prompt = (
        MODE_INSTRUCTIONS[mode]
        + chabad_preamble
        + "\n\nGROUNDING SOURCES FROM LOCAL SYNAGOGUE LIBRARY (use these exact citations & facts; do not fabricate quotes):\n"
        + (context_str or "(No direct local excerpt matched — answer faithfully from verified Orthodox Torah/Tanakh scholarship and note the relevant books/chapters.)")
    )

    messages = []
    for h in (history or [])[-6:]:
        if h.get("role") in ("user", "assistant") and h.get("content"):
            messages.append({"role": h["role"], "content": str(h["content"])[:1500]})
    messages.append({"role": "user", "content": question})

    backend_used = None
    fallback_note = ""
    yield {"type": "sources", "sources": sources}

    # 1. Try optional Cloud / OpenRouter / Custom OpenAI-Compatible API if configured
    if use_cloud:
        try:
            gen = (
                _stream_cloud_openai_compat(cfg, system_prompt, messages, provider=cloud_prov)
                if cloud_prov in ("openrouter", "openai", "custom_openai")
                else _stream_cloud_anthropic(cfg, system_prompt, messages)
                if cloud_prov == "anthropic"
                else _stream_cloud_gemini(cfg, system_prompt, messages)
            )
            emitted = False
            for tok in gen:
                emitted = True
                yield {"type": "token", "text": tok}
            if emitted:
                m_lbl = (cfg.get("cloud_model") or "").strip()
                backend_used = f"cloud:{cloud_prov}" + (f"/{m_lbl}" if m_lbl else "")
                yield {"type": "done", "backend": backend_used}
                return
        except Exception as e:
            fallback_note = f"{cloud_prov} unavailable ({type(e).__name__}); fell back to local"

    # 2. Try Own Inference Server / Remote Data Center Ollama (fast 3s health probe so offline fallback is instant!)
    if use_remote_ollama:
        try:
            probe = list_ollama_models(remote_url)
            if probe.get("ok"):
                r_model = remote_model or (probe["models"][0] if probe.get("models") else cfg.get("ollama_model", "qwen2.5:3b"))
                emitted = False
                for tok in _stream_ollama(cfg, system_prompt, messages, base_url=remote_url, model_override=r_model, remote=True):
                    emitted = True
                    yield {"type": "token", "text": tok}
                if emitted:
                    backend_used = f"datacenter:ollama/{r_model}"
                    yield {"type": "done", "backend": backend_used}
                    return
        except Exception as e:
            fallback_note = f"remote server unavailable ({type(e).__name__}); fell back to local"

    # 3. Local Offline Ollama (100% On-Device Fallback)
    try:
        emitted = False
        for tok in _stream_ollama(cfg, system_prompt, messages):
            emitted = True
            yield {"type": "token", "text": tok}
        if emitted:
            backend_used = f"local:ollama/{cfg.get('ollama_model', 'qwen2.5:3b')}"
            ev = {"type": "done", "backend": backend_used}
            if fallback_note:
                ev["fallback_note"] = fallback_note
            yield ev
            return
    except Exception:
        pass

    # 4. Verbatim Local Library Fallback (never fails even if Ollama is restarting)
    yield {"type": "token", "text": _fallback_verbatim_answer(question, sources)}
    yield {"type": "done", "backend": "local:verbatim-library"}


def test_ai_connection(cfg_override: dict = None) -> dict:
    """Fast end-to-end ping of the configured AI provider for 1-click verification in Settings."""
    import time
    cfg = load_config()
    if isinstance(cfg_override, dict):
        for k in ("cloud_provider", "cloud_model", "cloud_api_key", "cloud_base_url", "remote_ollama_url", "remote_ollama_model", "ollama_url", "ollama_model"):
            val = cfg_override.get(k)
            if val is not None and not (k == "cloud_api_key" and ("..." in str(val) or str(val) == "***")):
                cfg[k] = val
    prov = (cfg.get("cloud_provider") or "none").lower().strip()
    t0 = time.monotonic()
    sys_p = "Reply in one short sentence."
    msgs = [{"role": "user", "content": "Say Shalom and confirm your model name."}]
    try:
        chunks = []
        if prov in ("openrouter", "openai", "custom_openai"):
            for tok in _stream_cloud_openai_compat(cfg, sys_p, msgs, provider=prov):
                chunks.append(tok)
                if len("".join(chunks)) > 160:
                    break
            used = f"{prov}/{cfg.get('cloud_model') or 'default'}"
        elif prov == "anthropic":
            for tok in _stream_cloud_anthropic(cfg, sys_p, msgs):
                chunks.append(tok)
                if len("".join(chunks)) > 160:
                    break
            used = f"anthropic/{cfg.get('cloud_model') or 'claude-3-5-sonnet-latest'}"
        elif prov == "gemini":
            for tok in _stream_cloud_gemini(cfg, sys_p, msgs):
                chunks.append(tok)
                if len("".join(chunks)) > 160:
                    break
            used = f"gemini/{cfg.get('cloud_model') or 'gemini-2.5-flash'}"
        elif prov == "remote_ollama":
            r_url = (cfg.get("remote_ollama_url") or "").strip()
            if not r_url:
                return {"ok": False, "error": "Enter your Remote Inference Server URL first (e.g. http://100.x.x.x:11434)."}
            r_mod = (cfg.get("remote_ollama_model") or "").strip() or "qwen2.5:3b"
            for tok in _stream_ollama(cfg, sys_p, msgs, base_url=r_url, model_override=r_mod, remote=True):
                chunks.append(tok)
                if len("".join(chunks)) > 160:
                    break
            used = f"datacenter:ollama/{r_mod}"
        else:
            for tok in _stream_ollama(cfg, sys_p, msgs):
                chunks.append(tok)
                if len("".join(chunks)) > 160:
                    break
            used = f"local:ollama/{cfg.get('ollama_model', 'qwen2.5:3b')}"
        ms = int((time.monotonic() - t0) * 1000)
        return {"ok": True, "backend": used, "latency_ms": ms, "preview": "".join(chunks).strip()[:200]}
    except Exception as e:
        ms = int((time.monotonic() - t0) * 1000)
        return {"ok": False, "backend": prov, "latency_ms": ms, "error": str(e)}


def ask_sync(question: str, mode: str = "all", history: list = None) -> dict:
    chunks = []
    sources = {}
    backend = ""
    for ev in stream_answer(question, mode=mode, history=history):
        if ev["type"] == "sources":
            sources = ev["sources"]
        elif ev["type"] == "token":
            chunks.append(ev["text"])
        elif ev["type"] == "done":
            backend = ev["backend"]
    return {"answer": "".join(chunks), "sources": sources, "backend": backend}
