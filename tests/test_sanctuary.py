#!/usr/bin/env python3
"""
Torah Sanctuary OS — Pure-Stdlib Automated Test Suite.

Run offline repo checks anywhere:
    python3 -m unittest discover -s tests -v

Include live HTTP endpoint checks against a running Sanctuary node:
    TORAH_TEST_URL=http://127.0.0.1:8080 python3 -m unittest discover -s tests -v
"""

import datetime
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import ai_engine
import broadcast_hub
import community_hub
import sacred_astronomy as sa
import sacred_liturgy
import sanctuary_rich_data as srd
import shul_events
import torah_db


class TestSacredAstronomy(unittest.TestCase):
    def test_hebrew_calendar_benchmarks(self):
        # Verified exact Dershowitz-Reingold Gregorian -> Hebrew mappings
        cases = [
            (datetime.date(2025, 10, 2), (5786, 7, 10)),   # Yom Kippur 5786
            (datetime.date(2026, 4, 2), (5786, 1, 15)),    # Pesach I 5786
            (datetime.date(2026, 9, 12), (5787, 7, 1)),    # Rosh Hashanah 5787
            (datetime.date(2026, 11, 21), (5787, 9, 11)),  # 11 Kislev 5787
            (datetime.date(2026, 11, 22), (5787, 9, 12)),  # 12 Kislev 5787
            (datetime.date(2026, 12, 5), (5787, 9, 25)),   # Chanukah I 5787
            (datetime.date(2027, 3, 23), (5787, 13, 14)),  # Purim (Adar II) 5787 leap year
        ]
        for gdate, expected in cases:
            hd = sa.gregorian_to_hebrew(gdate)
            self.assertEqual((hd["year"], hd["month"], hd["day"]), expected, f"Mismatch on {gdate}")

    def test_brussels_zmanim_and_astronomy(self):
        snap = sa.get_sacred_moment()
        self.assertIn("hebrew_date", snap)
        self.assertIn("sun", snap)
        self.assertIn("moon", snap)
        self.assertTrue(0.0 <= snap["moon"]["illumination_pct"] <= 100.0)
        # Mizrach Jerusalem bearing from Brussels ~118 deg ESE
        if "Brussels" in snap["location"]["city"]:
            self.assertTrue(115.0 <= snap["mizrach"]["bearing_deg"] <= 122.0)

        zmap = {z["key"]: z["time"] for z in snap["zmanim"]}
        for req_k in ("alot", "sunrise", "shema_gra", "chatzot", "plag_hamincha", "candle_lighting", "sunset", "tzeit"):
            self.assertTrue(zmap.get(req_k), f"Missing zman {req_k}")
        # Strict chronological ordering for daytime Zmanim
        ordered = ["alot", "sunrise", "shema_gra", "chatzot", "plag_hamincha", "candle_lighting", "sunset", "tzeit"]
        times = [zmap[k] for k in ordered]
        self.assertEqual(times, sorted(times), f"Zmanim out of order: {list(zip(ordered, times))}")

    def test_milestones_and_city_presets(self):
        self.assertGreaterEqual(len(sa.CITY_PRESETS), 9)
        snap = sa.get_sacred_moment()
        ms = snap["year_context"]["milestones"]
        self.assertIn("next_rosh_chodesh", ms)
        self.assertGreaterEqual(len(ms["upcoming_holidays"]), 4)
        self.assertIn(len(ms["wheel_months"]), (12, 13))


class TestRichVisualAtlas(unittest.TestCase):
    def test_all_art_assets_exist(self):
        art_dir = ROOT / "static" / "art"
        jpgs = list(art_dir.glob("*.jpg"))
        self.assertGreaterEqual(len(jpgs), 16)
        combined = (ROOT / "sanctuary_rich_data.py").read_text(encoding="utf-8") + (ROOT / "static" / "index.html").read_text(encoding="utf-8")
        refs = set(re.findall(r"/art/([a-z0-9\-]+\.jpg)", combined))
        missing = [r for r in sorted(refs) if not (art_dir / r).exists()]
        self.assertEqual(missing, [], f"Missing referenced art files: {missing}")

    def test_atlas_completeness(self):
        self.assertGreaterEqual(len(srd.list_symbols()), 12)
        self.assertGreaterEqual(len(srd.list_characters()), 12)
        self.assertGreaterEqual(len(srd.list_timeline()), 10)
        self.assertGreaterEqual(len(srd.list_quizzes()), 35)
        self.assertGreaterEqual(len(srd.CHARACTER_SCENES), 15)
        self.assertGreaterEqual(len(srd.HEBREW_WORDS), 10)
        self.assertGreaterEqual(len([k for k in srd.STORY_ANATOMY if k != "default"]), 14)

        for q in srd.list_quizzes():
            self.assertTrue(0 <= q["correct_idx"] < len(q["options"]), f"Bad correct_idx in {q['id']}")
            self.assertTrue(q.get("reveal_fact"), f"Missing reveal_fact in {q['id']}")

        for era in srd.list_timeline():
            self.assertIn(era["story_slug"], srd.STORY_ENRICHMENT, f"Unknown timeline story {era['story_slug']}")

    def test_verse_cast_detection(self):
        cast = srd.detect_verse_cast("Jacob sent angels ahead to meet Esau while Rachel watched")
        labels = [c["label"] for c in cast]
        self.assertGreaterEqual(len(labels), 3)

    def test_zero_duplicate_art_across_week_and_day(self):
        # All 7 days of Vayishlach must have 7 distinct hero paintings
        week_arts = [srd.select_daily_visual_theme("vayishlach", day_index=d)["art"] for d in range(7)]
        self.assertEqual(len(week_arts), len(set(week_arts)), f"Duplicate daily hero arts across week: {week_arts}")
        # Within a single day's slides, zero paintings may repeat
        sample_slides = [
            {"kind": "banner", "title": "Vayishlach", "en_text": "Jacob wrestled the angel at dawn"},
            {"kind": "verse", "ref": "Genesis 33:1", "title": "Genesis 33:1", "en_text": "Esau came with four hundred men"},
            {"kind": "verse", "ref": "Genesis 33:2", "title": "Genesis 33:2", "en_text": "Esau came and Jacob divided the children"},
            {"kind": "verse", "ref": "Genesis 33:4", "title": "Genesis 33:4", "en_text": "Esau ran to meet him and embraced and kissed him"},
            {"kind": "verse", "ref": "Genesis 33:5", "title": "Genesis 33:5", "en_text": "Esau asked who are these with you"},
        ]
        srd.assign_unique_slide_illustrations(sample_slides, parasha_key="vayishlach", day_index=2, primary_art=week_arts[2])
        shown = [s["art"] for s in sample_slides if s.get("art")]
        self.assertEqual(len(shown), len(set(shown)), f"Duplicate slide arts within one day: {shown}")

    def test_story_locked_art_and_100pct_bespoke_hotspots(self):
        import art_explanations
        raw = art_explanations.ART_EXPLANATIONS
        self.assertEqual(len(raw), len(srd.ALL_ILLUMINATED_ARTS))
        for art_path, entry in raw.items():
            spots = entry.get("hotspots") or []
            self.assertEqual(len(spots), 3, f"Expected 3 bespoke hotspots for {art_path}")
        forbidden = {"/art/jacob-esau-reunion.jpg", "/art/burning-bush.jpg", "/art/exodus-sea.jpg", "/art/daniel-babylon-window.jpg"}
        for slug in ("vayeshev", "miketz"):
            safe = set(srd.get_parasha_safe_gallery(slug))
            self.assertFalse(safe & forbidden, f"Off-story paintings leaked into {slug}: {safe & forbidden}")
            slides = [
                {"kind": "banner", "title": f"Parashat {slug}", "en_text": "Joseph dreamed of sheaves and stars"},
                {"kind": "verse", "ref": "Genesis 37:24", "title": "Genesis 37:24", "en_text": "They cast him into the empty pit", "commentary": "Rashi (Shabbat 22a): no water in it"},
                {"kind": "verse", "ref": "Genesis 37:28", "title": "Genesis 37:28", "en_text": "They sold Joseph for twenty pieces of silver"},
                {"kind": "verse", "ref": "Genesis 37:34", "title": "Genesis 37:34", "en_text": "Jacob tore his garments and mourned and wept"},
            ]
            srd.assign_unique_slide_illustrations(slides, parasha_key=slug, day_index=2, primary_art="/art/joseph-pit-caravan.jpg")
            arts = {s.get("art") for s in slides}
            self.assertFalse(arts & forbidden, f"Off-story painting assigned in {slug}: {arts & forbidden}")
            self.assertEqual(slides[2]["art"], "/art/joseph-silver-coins-midianites.jpg")
            self.assertEqual(slides[3]["art"], "/art/jacob-torn-coat-hebron.jpg")

    def test_all_54_parashiyot_zero_story_locked_leaks_and_zero_week_dupes(self):
        slugs = sorted(set(list(srd.PARASHA_STORY_ARTS.keys()) + [
            "bereshit","noach","lech-lecha","vayera","chayei-sarah","toldot","vayetzei","vayishlach","vayeshev","miketz","vayigash","vayechi",
            "shemot","vaera","bo","beshalach","yitro","mishpatim","terumah","tetzaveh","ki-tisa","vayakhel","pekudei",
            "vayikra","tzav","shemini","tazria","metzora","acharei-mot","kedoshim","emor","behar","bechukotai",
            "bamidbar","naso","behaalotecha","shelach","korach","chukat","balak","pinchas","matot","masei",
            "devarim","vaetchanan","eikev","reeh","shoftim","ki-teitzei","ki-tavo","nitzavim","vayeilech","haazinu","vezot-haberachah",
        ]))
        for slug in slugs:
            week_arts = []
            for d_idx in range(7):
                art = srd.select_daily_visual_theme(parasha_key=slug, day_index=d_idx)["art"]
                week_arts.append(art)
                allowed = srd.STORY_LOCKED_PARASHA_ARTS.get(art)
                if allowed:
                    self.assertIn(slug, allowed, f"Story-locked {art} leaked into {slug} day {d_idx}")
            self.assertEqual(len(set(week_arts)), 7, f"Duplicate hero painting in {slug}: {week_arts}")


class TestBroadcastHub(unittest.TestCase):
    def test_omarchy_shul_mesh(self):
        import shul_mesh
        caps = shul_mesh.detect_omarchy_capabilities(force=True)
        self.assertIn("hostname", caps)
        self.assertIn("tailscale", caps)
        beacon = shul_mesh.build_beacon()
        self.assertTrue(beacon.get("ok"))
        self.assertTrue(beacon.get("protocol", "").startswith("torah-sanctuary"))
        jp = shul_mesh.build_join_pack()
        self.assertIn("/watch", jp.get("watch_url", ""))
        self.assertIn("broadcast_follow_url", jp.get("join_command", ""))

    def test_broadcast_lifecycle(self):
        st0 = broadcast_hub.get_state(include_deck=False)
        self.assertIn("active", st0)
        st1 = broadcast_hub.start_broadcast(deck_kind="character", deck_slug="moses", slide_idx=0, public_tunnel=False)
        try:
            self.assertTrue(st1["active"])
            self.assertEqual(st1["slide_idx"], 0)
            st2 = broadcast_hub.sync_broadcast(slide_idx=2)
            self.assertEqual(st2["slide_idx"], 2)
        finally:
            st3 = broadcast_hub.stop_broadcast()
            self.assertFalse(st3["active"])

    def test_qr_svg_generation(self):
        svg = broadcast_hub.generate_qr_svg("https://theshul.eu/watch")
        self.assertTrue(b"<svg" in svg.lower())


class TestFrontendAndConfig(unittest.TestCase):
    def test_config_example_matches_defaults(self):
        cfg = json.loads((ROOT / "config.example.json").read_text(encoding="utf-8"))
        for k in ("synagogue_name", "ollama_model", "max_sanctuary_volume", "os_color_temp_sync", "broadcast_follow_url"):
            self.assertIn(k, cfg)
            self.assertIn(k, ai_engine.DEFAULT_CONFIG)

    def test_html_js_syntax_with_node(self):
        if not shutil.which("node"):
            self.skipTest("node not installed")
        for fname in ("static/index.html", "static/watch.html", "static/give.html"):
            html = (ROOT / fname).read_text(encoding="utf-8")
            scripts = re.findall(r"<script[^>]*>(.*?)</script>", html, flags=re.S)
            self.assertTrue(scripts, f"No script blocks in {fname}")
            for i, sc in enumerate(scripts):
                with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as tf:
                    tf.write(sc)
                    tmp = tf.name
                try:
                    res = subprocess.run(["node", "--check", tmp], capture_output=True, text=True)
                    self.assertEqual(res.returncode, 0, f"JS syntax error in {fname} script #{i}:\n{res.stderr}")
                finally:
                    pathlib.Path(tmp).unlink(missing_ok=True)


@unittest.skipUnless(torah_db.DB_PATH.exists(), "Local torah.db not present in this checkout")
class TestDatabaseAndRAG(unittest.TestCase):
    def test_corpus_integrity(self):
        st = torah_db.get_stats()
        self.assertEqual(st["books"], 39)
        self.assertGreaterEqual(st["verses"], 23000)
        self.assertGreaterEqual(st["commentaries"], 21000)
        self.assertEqual(st["parashiyot"], 54)

    def test_rag_diversity_and_word_boundaries(self):
        ctx, src = ai_engine.build_rag_context("What does Or HaChaim say about Exodus 1:1?", mode="scholar", compact=True)
        comms = [c["commentator"] for c in src["commentaries"]]
        self.assertGreaterEqual(len(set(comms)), 3, f"Expected >=3 distinct commentators, got {comms}")
        self.assertLessEqual(len(ctx), 2500)

        # Ensure 'book' never falsely triggers Parashat Bo
        _ctx_j, src_j = ai_engine.build_rag_context("Tell me about the Book of Jonah", mode="all", compact=True)
        self.assertNotIn("Bo", [p["en_name"] for p in src_j["parashiyot"]])

    def test_rag_precision_real_congregation_queries(self):
        """Regression guard: Ask AI RAG must pull on-topic verses, commentaries & live Shul sources with zero off-story leaks."""
        # 1. Parashat Terumah + Menorah must hit Exodus 25:31+ (NOT Genesis 9/41 or Noah's Ark!)
        _c1, s1 = ai_engine.build_rag_context("Explain the seven-branched Menorah in Parashat Terumah", mode="all", compact=False)
        v1 = [v["ref"] for v in s1["verses"]]
        self.assertTrue(any(r.startswith("Exodus 25:3") for r in v1), f"Expected Exodus 25:3x Menorah verses, got {v1}")
        self.assertFalse(any(r.startswith("Genesis") for r in v1), f"Off-story Genesis leak on Terumah: {v1}")
        self.assertFalse(any("Noah" in d["title"] for d in s1["documents"]), f"Off-story Noah doc on Terumah: {s1['documents']}")

        # 2. Judah pleading for Benjamin must hit Genesis 44 (NOT Nehemiah/Chronicles or Noah's Ark!)
        _c2, s2 = ai_engine.build_rag_context("What does Rashi say about Judah pleading for Benjamin?", mode="all", compact=False)
        v2 = [v["ref"] for v in s2["verses"]]
        self.assertTrue(any(r.startswith("Genesis 44:") for r in v2), f"Expected Genesis 44 verses, got {v2}")
        self.assertTrue(any(c["commentator"] == "Rashi" for c in s2["commentaries"]), f"Expected Rashi commentary, got {s2['commentaries']}")
        self.assertFalse(any("Noah" in d["title"] for d in s2["documents"]))

        # 3. Brussels Shabbat candle lighting & Rabbi Michoel must surface authoritative live theshul.eu / Chabad source cards
        _c3, s3 = ai_engine.build_rag_context("What time is Shabbat candle lighting in Brussels?", mode="all", compact=False)
        self.assertTrue(any(d.get("category") == "live_shul" for d in s3["documents"]), f"Expected live_shul source card, got {s3['documents']}")

        # 4. Chanukah lighting must NOT pull random Psalms 119 verses
        _c4, s4 = ai_engine.build_rag_context("What are the laws of Chanukah menorah lighting?", mode="all", compact=False)
        v4 = [v["ref"] for v in s4["verses"]]
        self.assertFalse(any(r.startswith("Psalms 119") for r in v4), f"Off-topic Psalms 119 leak on Chanukah: {v4}")
        self.assertTrue(any("Festival" in d["title"] for d in s4["documents"]), f"Expected Festival dossier, got {s4['documents']}")

        # 5. Pesach Seder must surface Complete Passover Haggadah
        _c5, s5 = ai_engine.build_rag_context("When is Pesach 5787 and what are the Seder mitzvot?", mode="all", compact=False)
        self.assertTrue(any("Haggadah" in d["title"] for d in s5["documents"]), f"Expected Haggadah dossier, got {s5['documents']}")

    def test_weekly_shul_mailing(self):
        m = shul_events.generate_weekly_mailing()
        for needle in (
            "Halachic Zmanim",
            "Next Rosh Chodesh",
            "Applying It in Today",
            "Hebrew Word &amp; Root of the Week",
            "Shabbat Table Riddle of the Week",
        ):
            self.assertIn(needle, m["html"])

        # Regression guard: real Brussels synagogue services & classes must always appear BEFORE Website News articles
        ev_data = shul_events.list_events()
        evs = ev_data["events"]
        self.assertGreaterEqual(len(evs), 5)
        self.assertNotEqual(evs[0].get("category"), "Website News", "Website News must never bury synagogue services")
        news_only = [e for e in evs if e.get("category") == "Website News"]
        self.assertLessEqual(len(news_only), 6, "Website News should be capped to freshest 6 items")

    def test_liturgy_psalms_tefillin_meals_songs_and_holidays(self):
        lit = sacred_liturgy.get_today_liturgy()
        self.assertGreaterEqual(len(lit["shir_shel_yom"]["verses"]), 5)
        self.assertGreaterEqual(len(lit["monthly_tehillim"]["psalms"]), 1)
        self.assertGreaterEqual(len(lit["tefillin"]["steps"]), 7)
        self.assertGreaterEqual(len(lit["before_meal_blessings"]), 7)
        self.assertGreaterEqual(len(lit["after_meal_blessings"]["birkat_hamazon"]["sections"]), 6)
        self.assertGreaterEqual(len(lit["songs"]), 11)
        self.assertIn("say_with_me", lit["tefillin"])
        self.assertGreaterEqual(len(lit["tefillin"]["say_with_me"]), 5)
        self.assertIn("melody", lit["songs"][0])

        heritage = sacred_liturgy.get_community_heritage()
        self.assertGreaterEqual(heritage["count"], 18)
        kinds = {it["kind"] for it in heritage["items"]}
        for required_kind in ("birthday", "memoriam", "community", "wit"):
            self.assertIn(required_kind, kinds)

        aliyah = sacred_liturgy.get_aliyah_coach()
        self.assertEqual(len(aliyah["steps"]), 4)
        self.assertTrue(all(s.get("hebrew") and s.get("translit") for s in aliyah["steps"]))

        bm = sacred_liturgy.find_bar_bat_mitzvah("2014-05-15", kind="bar", after_sunset=False)
        self.assertIn("Bar Mitzvah", bm["ceremony_type"])
        self.assertTrue(bm["parasha"]["en_name"])
        self.assertTrue(bm["parasha"]["torah_ref"])
        self.assertTrue(bm["shabbat_gregorian"])
        self.assertIn("hebrew_birthday", bm)

        dvar_en = shul_events.generate_rabbi_dvar_torah(lang="en")
        self.assertTrue(dvar_en["torah_ref"])
        self.assertIn("Shabbat Shalom", dvar_en["whatsapp_text"])
        self.assertGreaterEqual(len(dvar_en["commentators"]), 2)
        dvar_fr = shul_events.generate_rabbi_dvar_torah(lang="fr")
        self.assertIn("Chabbat Chalom", dvar_fr["whatsapp_text"])

    def test_scripture_foundation_and_studio_voice(self):
        import scripture_foundation
        import voice_engine
        f = scripture_foundation.get_foundation_dossier(parasha_slug="vayishlach")
        self.assertGreaterEqual(len(f["coinciding_scripture"]), 2)
        self.assertTrue(all(p["verified_from_db"] for p in f["coinciding_scripture"]))
        self.assertGreaterEqual(len(f["interpretations"]), 2)
        for it in f["interpretations"]:
            self.assertEqual(it["tier"], "CITED_INTERPRETATION")
            self.assertTrue(bool(it.get("counter_or_other_lens")))
        self.assertEqual(voice_engine.detect_language("שְׁמַע יִשְׂרָאֵל", "auto"), "he")
        self.assertEqual(voice_engine.detect_language("In the beginning", "auto"), "en")
        self.assertIn("אֲדֹנָי", voice_engine.clean_for_speech("בָּרוּךְ אַתָּה ה׳", lang="he"))

        import sacred_books
        lib = sacred_books.get_books_library()
        self.assertGreaterEqual(len(lib["haggadah"]["steps"]), 14)
        self.assertGreaterEqual(len(lib["siddur_blessings"]), 10)
        self.assertEqual(len(lib["five_megillot"]), 5)
        self.assertGreaterEqual(len(lib["classical_reference_map"]), 5)
        self.assertTrue(any("Yerushalmi" in c["title"] for c in lib["classical_reference_map"]))
        daf = sacred_books.get_daily_daf_yomi("2026-11-22")
        self.assertEqual(daf["display_en"], "Arakhin 5")
        self.assertEqual(daf["total_folios"], 2711)
        self.assertGreaterEqual(len(lib["twin_talmuds"]["famous_yerushalmi_teachings"]), 4)
        self.assertGreaterEqual(sacred_books.index_into_db(), 3)

        import shul_updater
        vinfo = shul_updater.get_local_version()
        self.assertIn("short_sha", vinfo)
        self.assertIn("shabbat_stillness", vinfo)

        import torah_scribe
        hr = torah_scribe.check_resource_headroom()
        self.assertIn("can_dream", hr)
        self.assertIn("load_1m", hr)
        self.assertTrue(torah_scribe._looks_like_bot_challenge(403, "<title>Just a moment...</title>challenges.cloudflare.com"))
        j_evs = torah_scribe._extract_jsonld_events('<script type="application/ld+json">{"@type":"Event","name":"Shabbat Dinner","startDate":"2026-12-04T19:00"}</script>')
        self.assertEqual(len(j_evs), 1)
        self.assertEqual(j_evs[0]["title"], "Shabbat Dinner")
        rss_items = torah_scribe._parse_rss_or_atom('<rss><channel><item><title>Chanukah Lighting</title><description>Public Menorah in Brussels</description><link>https://theshul.eu</link></item></channel></rss>')
        self.assertEqual(len(rss_items), 1)
        parsed_dream = torah_scribe._parse_dream_output('{"needs":["Connect public ICS feed"],"wants":["Add kids Chanukah quiz"],"dream_plan":"Deepen Brussels holiday context","new_facts":[{"category":"calendar","title":"Chanukah Prep","content":"Chanukah starts 25 Kislev."}]}', "Vayishlach", "Chanukah")
        self.assertEqual(parsed_dream["needs"][0], "Connect public ICS feed")
        self.assertEqual(len(parsed_dream["new_facts"]), 1)
        df = torah_scribe.get_dreams_and_facts(limit=3)
        self.assertIn("headroom", df)
        self.assertIn("dreams", df)
        self.assertIn("facts", df)

        ps23 = sacred_liturgy.get_psalm_chapter(23)
        self.assertEqual(ps23["chapter"], 23)
        self.assertEqual(ps23["verses_count"], 6)

        hols = sacred_liturgy.get_holidays_encyclopedia()
        self.assertGreaterEqual(len(hols["holidays"]), 11)
        art_dir = ROOT / "static" / "art"
        for h in hols["holidays"]:
            self.assertGreaterEqual(len(h["prominent_celebrations"]), 2, f"Missing prominent stories in {h['slug']}")
            self.assertTrue((art_dir / h["art"].replace("/art/", "")).exists(), f"Missing holiday art {h['art']}")

    def test_sqlite_context_managers_close_connections(self):
        """Regression guard: exiting `with get_conn()` must close FDs so server.py never leaks memory or handles."""
        import sqlite3
        import torah_db, community_hub, shul_campaigns, shul_events
        for mod in (torah_db, community_hub, shul_campaigns, shul_events):
            with mod.get_conn() as conn:
                self.assertEqual(conn.execute("SELECT 1").fetchone()[0], 1)
            with self.assertRaises(sqlite3.ProgrammingError):
                conn.execute("SELECT 1")

    def test_community_syndication_and_sponsorships(self):
        items = community_hub.list_sponsorship_items()
        self.assertGreaterEqual(len(items), 7)
        rss = community_hub.build_rss_xml("127.0.0.1:8080")
        self.assertIn("<rss version=\"2.0\"", rss)
        self.assertIn("<item>", rss)
        emb = community_hub.build_embed_js("127.0.0.1:8080")
        self.assertIn("document.createElement('div')", emb)
        pack = community_hub.build_syndication_pack("127.0.0.1:8080")
        for ch in ("rss", "website", "email", "whatsapp", "sms", "eventbrite", "pr"):
            self.assertIn(ch, pack["channels"], f"Missing syndication channel {ch}")


LIVE_URL = os.environ.get("TORAH_TEST_URL", "").rstrip("/")


@unittest.skipUnless(bool(LIVE_URL), "Set TORAH_TEST_URL=http://127.0.0.1:8080 to run live HTTP tests")
class TestLiveHTTP(unittest.TestCase):
    def test_all_core_endpoints_200(self):
        endpoints = [
            "/",
            "/watch",
            "/give",
            "/feed.xml",
            "/embed.js",
            "/api/give/qr.svg",
            "/api/give/items",
            "/api/dedications",
            "/api/connect/messages",
            "/api/system/update-status?local=1",
            "/api/system/os-health",
            "/api/talmud/daf-yomi",
            "/api/syndication/pack",
            "/api/today",
            "/api/today?date=2026-11-15",
            "/api/celestial",
            "/api/characters",
            "/api/symbols",
            "/api/timeline",
            "/api/quizzes",
            "/api/liturgy/today",
            "/api/liturgy/psalm?chapter=24",
            "/api/liturgy/aliyah-coach",
            "/api/liturgy/barmitzvah?birth=2014-05-15&type=bar",
            "/api/community/heritage",
            "/api/holidays",
            "/api/foundation?parasha=vayishlach",
            "/api/books/library",
            "/api/admin/export-bundle",
            "/api/shul/events",
            "/api/shul/mailing",
            "/api/shul/dvar-torah?lang=en",
            "/api/shul/dvar-torah?lang=fr",
            "/api/scribe/status",
            "/api/scribe/dreams",
            "/api/broadcast/state",
            "/api/mesh/overview",
            "/api/mesh/beacon",
            "/api/mesh/incoming",
            "/api/mesh/join-qr.svg",
            "/art/esther-shushan.jpg",
            "/art/elijah-horeb.jpg",
            "/art/solomon-temple.jpg",
            "/art/promised-land.jpg",
        ]
        for ep in endpoints:
            with urllib.request.urlopen(LIVE_URL + ep, timeout=10) as r:
                body = r.read()
                self.assertEqual(r.status, 200, f"{ep} returned {r.status}")
                self.assertGreater(len(body), 20, f"{ep} returned empty body")


if __name__ == "__main__":
    unittest.main()
