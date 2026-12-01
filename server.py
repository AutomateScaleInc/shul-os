#!/usr/bin/env python3
"""
Torah Sanctuary — Standalone Synagogue Kiosk & Study Web Server (Port 8080).
Pure Python standard library + SQLite FTS5 + Hybrid Ollama/Cloud streaming SSE.
"""

import base64
import hashlib
import http.server
import io
import json
import os
import pathlib
import secrets
import shutil
import socketserver
import subprocess
import tarfile
import tempfile
import threading
import time
import urllib.parse
import urllib.request

import ai_engine
import art_explanations
import broadcast_hub
import chabad_sources
import community_hub
import sacred_astronomy
import sacred_books
import sacred_liturgy
import sanctuary_rich_data
import scripture_foundation
import shul_campaigns
import shul_events
import shul_mesh
import shul_updater
import torah_db
import torah_scribe
import voice_engine
import wifi_manager

BASE_DIR = pathlib.Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
PORT = int(os.environ.get("TORAH_PORT", "8080"))
HOST = os.environ.get("TORAH_HOST", "0.0.0.0")

_OPENROUTER_PKCE: dict = {"verifier": "", "ts": 0.0}


def _launch_local_terminal() -> dict:
    """Launch a floating terminal directly in the Shul.OS directory on the local Wayland/X11 desktop."""
    env = dict(os.environ)
    uid = os.getuid()
    rt_dir = env.get("XDG_RUNTIME_DIR") or f"/run/user/{uid}"
    env["XDG_RUNTIME_DIR"] = rt_dir
    if not env.get("WAYLAND_DISPLAY"):
        rt_path = pathlib.Path(rt_dir)
        if rt_path.exists():
            socks = sorted(p.name for p in rt_path.glob("wayland-*") if not p.name.endswith(".lock"))
            if socks:
                env["WAYLAND_DISPLAY"] = socks[0]
    if not env.get("HYPRLAND_INSTANCE_SIGNATURE"):
        hypr_dir = pathlib.Path(rt_dir) / "hypr"
        if hypr_dir.exists():
            sigs = [p.name for p in hypr_dir.iterdir() if p.is_dir()]
            if sigs:
                env["HYPRLAND_INSTANCE_SIGNATURE"] = sigs[0]

    dev_bin = pathlib.Path.home() / ".local" / "bin" / "shul-dev"
    shell_cmd = str(dev_bin) if dev_bin.exists() else f"cd {BASE_DIR} && exec bash -l"

    cmd = None
    if shutil.which("hyprctl") and shutil.which("foot"):
        cmd = ["hyprctl", "dispatch", "exec", f"[float;size 1180 740;center] foot -D {BASE_DIR} -e bash -lc '{shell_cmd}'"]
    elif shutil.which("foot"):
        cmd = ["foot", "-D", str(BASE_DIR), "-e", "bash", "-lc", shell_cmd]
    elif shutil.which("alacritty"):
        cmd = ["alacritty", "--working-directory", str(BASE_DIR)]
    elif shutil.which("kitty"):
        cmd = ["kitty", "--directory", str(BASE_DIR)]
    if not cmd:
        return {"ok": False, "error": "No supported terminal emulator (foot/alacritty/kitty) found on this host."}
    try:
        subprocess.Popen(cmd, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
        return {"ok": True, "launched": cmd[0], "cwd": str(BASE_DIR)}
    except Exception as e:
        return {"ok": False, "error": str(e)}


class ThreadedHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


class TorahHandler(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):
        pass

    def _send_json(self, obj, status: int = 200):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read_json_body(self) -> dict:
        try:
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(min(length, 262144))
            return json.loads(raw.decode("utf-8")) if raw else {}
        except Exception:
            return {}

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_DELETE(self):
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query)
        if parsed.path == "/api/shul/events":
            try:
                eid = int(qs.get("id", ["0"])[0])
                ok = shul_events.delete_event(eid)
                self._send_json({"ok": ok})
            except Exception as e:
                self._send_json({"error": str(e)}, status=400)
            return
        if parsed.path == "/api/give/items":
            try:
                iid = int(qs.get("id", ["0"])[0])
                ok = community_hub.delete_sponsorship_item(iid)
                self._send_json({"ok": ok})
            except Exception as e:
                self._send_json({"error": str(e)}, status=400)
            return
        if parsed.path == "/api/dedications":
            try:
                did = int(qs.get("id", ["0"])[0])
                ok = community_hub.delete_dedication(did)
                self._send_json({"ok": ok})
            except Exception as e:
                self._send_json({"error": str(e)}, status=400)
            return
        self.send_error(404, "Not Found")

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        qs = urllib.parse.parse_qs(parsed.query)

        if path in ("/", "/index.html"):
            index_p = STATIC_DIR / "index.html"
            if not index_p.exists():
                self.send_error(404, "UI not found")
                return
            body = index_p.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-cache")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if path in ("/watch", "/watch/"):
            wp = STATIC_DIR / "watch.html"
            if not wp.exists():
                self.send_error(404, "Watch view not found")
                return
            body = wp.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-cache")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if path in ("/give", "/give/", "/donate", "/sponsor"):
            gp = STATIC_DIR / "give.html"
            if not gp.exists():
                self.send_error(404, "Give page not found")
                return
            body = gp.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-cache")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if path in ("/under-the-hood", "/under-the-hood/", "/deck", "/presentation"):
            dp = STATIC_DIR / "under-the-hood.html"
            if not dp.exists():
                self.send_error(404, "Presentation not found")
                return
            body = dp.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-cache")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if path in ("/install.sh", "/shul-os/install.sh"):
            base_u = community_hub.get_public_base_url(self.headers.get("Host", ""))
            script = (
                "#!/usr/bin/env bash\n"
                "# Shul.OS — Self-Replicating Open-Source Installer (MIT License)\n"
                "set -euo pipefail\n"
                f"HUB_URL=\"${{SHUL_OS_HUB:-{base_u}}}\"\n"
                "DEST=\"${SHUL_OS_DIR:-$HOME/shul-os}\"\n"
                "echo \"✡ Downloading Shul.OS from $HUB_URL ...\"\n"
                "mkdir -p \"$DEST\"\n"
                "curl -fsSL \"$HUB_URL/download/shul-os.tar.gz\" | tar -xz -C \"$DEST\" --strip-components=1\n"
                "cd \"$DEST\" && chmod +x install-shul-os.sh shul-os-launch.sh\n"
                "exec ./install-shul-os.sh --follow \"$HUB_URL\" \"$@\"\n"
            ).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/x-shellscript; charset=utf-8")
            self.send_header("Content-Disposition", 'inline; filename="install-shul-os.sh"')
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Content-Length", str(len(script)))
            self.end_headers()
            self.wfile.write(script)
            return

        if path in ("/download/shul-os.tar.gz", "/shul-os.tar.gz"):
            # Build clean open-source Shul.OS tarball on the fly (strict allowlist — NEVER includes config.json, keys, or private DB!)
            buf = io.BytesIO()
            with tarfile.open(fileobj=buf, mode="w:gz") as tf:
                for p in sorted(BASE_DIR.iterdir()):
                    if p.is_file() and p.name != "install-omarchy-shul.sh" and (
                        p.suffix in (".py", ".md", ".sh")
                        or p.name in ("LICENSE", "config.example.json")
                    ):
                        tf.add(p, arcname=f"shul-os/{p.name}")
                for sub in ("static", "tests"):
                    sp = BASE_DIR / sub
                    if sp.exists() and sp.is_dir():
                        for fp in sorted(sp.rglob("*")):
                            if fp.is_file() and "__pycache__" not in fp.parts:
                                rel = fp.relative_to(BASE_DIR)
                                tf.add(fp, arcname=f"shul-os/{rel.as_posix()}")
            raw = buf.getvalue()
            self.send_response(200)
            self.send_header("Content-Type", "application/gzip")
            self.send_header("Content-Disposition", 'attachment; filename="shul-os.tar.gz"')
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Cache-Control", "public, max-age=300")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
            return

        if path.startswith("/showcase/"):
            fname = os.path.basename(path)
            sp = STATIC_DIR / "showcase" / fname
            if not sp.exists() or not sp.is_file():
                self.send_error(404, "Showcase image not found")
                return
            body = sp.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "image/png")
            self.send_header("Cache-Control", "public, max-age=3600")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if path.startswith("/branding/"):
            fname = os.path.basename(path)
            bp = STATIC_DIR / "branding" / fname
            if not bp.exists() or not bp.is_file():
                self.send_error(404, "Branding asset not found")
                return
            ctype = "image/jpeg" if fname.lower().endswith((".jpg", ".jpeg")) else ("image/svg+xml" if fname.lower().endswith(".svg") else "image/png")
            body = bp.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", ctype)
            self.send_header("Cache-Control", "public, max-age=3600")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if path in ("/feed.xml", "/rss.xml"):
            xml_bytes = community_hub.build_rss_xml(self.headers.get("Host", "")).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/rss+xml; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Cache-Control", "no-cache")
            self.send_header("Content-Length", str(len(xml_bytes)))
            self.end_headers()
            self.wfile.write(xml_bytes)
            return

        if path == "/embed.js":
            js_bytes = community_hub.build_embed_js(self.headers.get("Host", "")).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/javascript; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Cache-Control", "no-cache")
            self.send_header("Content-Length", str(len(js_bytes)))
            self.end_headers()
            self.wfile.write(js_bytes)
            return

        if path == "/api/give/qr.svg":
            target_url = qs.get("url", [""])[0] or community_hub.get_give_url(self.headers.get("Host", ""))
            svg_bytes = broadcast_hub.generate_qr_svg(target_url)
            self.send_response(200)
            self.send_header("Content-Type", "image/svg+xml; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(svg_bytes)))
            self.end_headers()
            self.wfile.write(svg_bytes)
            return

        if path == "/api/give/items":
            cfg = ai_engine.load_config()
            base_u = community_hub.get_public_base_url(self.headers.get("Host", ""))
            self._send_json({
                "synagogue_name": cfg.get("synagogue_name", shul_events.SHUL_INFO["name"]),
                "rabbi_name": cfg.get("rabbi_name", "Rabbi Michoel Rosenblum"),
                "rabbi_whatsapp": cfg.get("rabbi_whatsapp", ""),
                "shul_address": cfg.get("shul_address", "Rue Froissart 109, 1040 Brussels"),
                "shul_website": cfg.get("shul_website", shul_events.SHUL_INFO["website"]),
                "give_url": base_u + "/give",
                "watch_url": base_u + "/watch",
                "tunnel_live": base_u.startswith("https://"),
                "checkout_url": cfg.get("donation_checkout_url", shul_events.SHUL_INFO["website"]),
                "items": community_hub.list_sponsorship_items(),
                "dedications": community_hub.list_dedications(active_only=True, limit=10),
            })
            return

        if path == "/api/dedications":
            deds = community_hub.list_dedications(active_only=False, limit=40)
            self._send_json({"dedications": deds, "count": len(deds)})
            return

        if path == "/api/system/update-status":
            local_only = qs.get("local", ["0"])[0] in ("1", "true", "yes")
            if local_only:
                self._send_json(shul_updater.get_local_version())
            else:
                self._send_json(shul_updater.check_for_updates())
            return

        if path == "/api/system/os-health":
            try:
                import importlib.util
                spec = importlib.util.spec_from_file_location("sacred_os_daemon", str(BASE_DIR / "sacred-os-daemon.py"))
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                self._send_json(mod.get_os_telemetry())
            except Exception as e:
                self._send_json({"error": str(e), "services": []}, status=200)
            return

        if path == "/api/talmud/daf-yomi":
            dt_str = qs.get("date", [""])[0].strip()
            self._send_json({
                "daf_yomi": sacred_books.get_daily_daf_yomi(dt_str),
                "twin_talmuds": sacred_books.TWIN_TALMUDS_GUIDE,
            })
            return

        if path == "/api/give/pledges":
            self._send_json({"pledges": community_hub.list_pledges()})
            return

        if path == "/api/connect/messages":
            msgs = community_hub.list_visitor_messages()
            self._send_json({"messages": msgs, "count": len(msgs)})
            return

        if path == "/api/syndication/pack":
            self._send_json(community_hub.build_syndication_pack(self.headers.get("Host", "")))
            return

        if path == "/api/broadcast/state":
            self._send_json(broadcast_hub.get_state(include_deck=True))
            return

        if path == "/api/mesh/overview":
            probe = qs.get("probe", ["0"])[0] in ("1", "true", "yes")
            self._send_json(shul_mesh.get_mesh_overview(probe=probe, request_host=self.headers.get("Host", "")))
            return

        if path == "/api/mesh/beacon":
            self._send_json(shul_mesh.build_beacon())
            return

        if path == "/api/mesh/discover":
            self._send_json(shul_mesh.discover_tailscale_sanctuaries())
            return

        if path == "/api/mesh/incoming":
            self._send_json(shul_mesh.get_active_incoming())
            return

        if path == "/api/mesh/join-qr.svg":
            pack = shul_mesh.build_join_pack(self.headers.get("Host", ""))
            svg_bytes = broadcast_hub.generate_qr_svg(pack["watch_url"])
            self.send_response(200)
            self.send_header("Content-Type", "image/svg+xml; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(svg_bytes)))
            self.end_headers()
            self.wfile.write(svg_bytes)
            return

        if path == "/api/mesh/deck-qr.svg":
            base_u = community_hub.get_public_base_url(self.headers.get("Host", ""))
            svg_bytes = broadcast_hub.generate_qr_svg(base_u + "/under-the-hood")
            self.send_response(200)
            self.send_header("Content-Type", "image/svg+xml; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(svg_bytes)))
            self.end_headers()
            self.wfile.write(svg_bytes)
            return

        if path == "/api/broadcast/qr.svg":
            svg_bytes = broadcast_hub.generate_qr_svg(qs.get("url", [""])[0])
            self.send_response(200)
            self.send_header("Content-Type", "image/svg+xml; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(svg_bytes)))
            self.end_headers()
            self.wfile.write(svg_bytes)
            return

        if path == "/api/broadcast/stream":
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream; charset=utf-8")
            self.send_header("Cache-Control", "no-cache")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Connection", "keep-alive")
            self.end_headers()
            q = broadcast_hub.subscribe()
            try:
                while True:
                    try:
                        msg = q.get(timeout=15.0)
                        self.wfile.write(f"data: {msg}\n\n".encode("utf-8"))
                        self.wfile.flush()
                    except Exception:
                        self.wfile.write(b": keepalive\n\n")
                        self.wfile.flush()
            except Exception:
                pass
            finally:
                broadcast_hub.unsubscribe(q)
            return

        if path.startswith("/art/"):
            fname = os.path.basename(path[5:])
            art_p = STATIC_DIR / "art" / fname
            if not art_p.is_file():
                self.send_error(404, "Art not found")
                return
            body = art_p.read_bytes()
            if fname.endswith(".svg"):
                ctype = "image/svg+xml; charset=utf-8"
            elif fname.endswith(".png"):
                ctype = "image/png"
            elif fname.endswith(".webp"):
                ctype = "image/webp"
            else:
                ctype = "image/jpeg"
            self.send_response(200)
            self.send_header("Content-Type", ctype)
            self.send_header("Cache-Control", "public, max-age=86400")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if path == "/api/symbols":
            self._send_json({"symbols": sanctuary_rich_data.list_symbols()})
            return

        if path == "/api/characters":
            self._send_json({"characters": sanctuary_rich_data.list_characters()})
            return

        if path == "/api/timeline":
            self._send_json({"timeline": sanctuary_rich_data.list_timeline()})
            return

        if path == "/api/quizzes":
            self._send_json({"quizzes": sanctuary_rich_data.list_quizzes()})
            return

        if path == "/api/liturgy/today":
            self._send_json(sacred_liturgy.get_today_liturgy())
            return

        if path == "/api/liturgy/aliyah-coach":
            self._send_json(sacred_liturgy.get_aliyah_coach())
            return

        if path == "/api/liturgy/barmitzvah":
            b_str = qs.get("birth", [""])[0].strip()
            c_type = qs.get("type", ["bar"])[0].strip()
            after_sun = qs.get("after_sunset", ["0"])[0].strip() in ("1", "true", "yes")
            self._send_json(sacred_liturgy.find_bar_bat_mitzvah(b_str, kind=c_type, after_sunset=after_sun))
            return

        if path == "/api/shul/dvar-torah":
            lang = qs.get("lang", ["en"])[0].strip()
            p_slug = qs.get("parasha", [""])[0].strip()
            self._send_json(shul_events.generate_rabbi_dvar_torah(parasha_slug=p_slug, lang=lang))
            return

        if path == "/api/liturgy/psalm":
            try:
                ch = int(qs.get("chapter", ["23"])[0])
            except ValueError:
                ch = 23
            self._send_json(sacred_liturgy.get_psalm_chapter(ch))
            return

        if path == "/api/holidays":
            self._send_json(sacred_liturgy.get_holidays_encyclopedia())
            return

        if path == "/api/community/heritage":
            self._send_json(sacred_liturgy.get_community_heritage())
            return

        if path == "/api/foundation":
            p_slug = qs.get("parasha", [""])[0].strip()
            topic = qs.get("topic", [""])[0].strip()
            self._send_json(scripture_foundation.get_foundation_dossier(parasha_slug=p_slug, topic=topic))
            return

        if path == "/api/books/library":
            self._send_json(sacred_books.get_books_library())
            return

        if path == "/api/admin/export-bundle":
            cfg = dict(ai_engine.load_config())
            cfg["cloud_api_key"] = ""  # Never export secret API keys
            cfg["rabbi_whatsapp"] = ""  # Never export private personal phone numbers in open-source bundle
            self._send_json({
                "bundle_version": "shulos-1.0",
                "license": "MIT",
                "config": cfg,
                "mesh_nodes": shul_mesh.list_nodes(probe=False),
                "sponsorship_items": community_hub.list_sponsorship_items(),
            })
            return

        if path == "/api/presentation":
            kind = qs.get("kind", ["parasha"])[0].strip().lower()
            slug = qs.get("slug", [""])[0].strip()
            self._send_json(sanctuary_rich_data.build_presentation(kind=kind, slug=slug))
            return

        if path == "/api/health":
            cfg = ai_engine.load_config()
            cprov = (cfg.get("cloud_provider") or "none").lower().strip()
            c_ready = (
                (cprov in ("openrouter", "openai", "anthropic", "gemini") and bool(cfg.get("cloud_api_key")))
                or (cprov == "custom_openai" and bool(cfg.get("cloud_base_url")))
                or (cprov == "remote_ollama" and bool(cfg.get("remote_ollama_url")))
            )
            self._send_json({
                "ok": True,
                "synagogue_name": cfg.get("synagogue_name", "Torah Sanctuary"),
                "stats": torah_db.get_stats(),
                "ollama": ai_engine.check_ollama_status(cfg),
                "voice": voice_engine.voice_status(),
                "voice_profile": cfg.get("voice_profile", "grand_narrator"),
                "cloud_configured": c_ready,
                "cloud_provider": cprov,
                "cloud_model": cfg.get("cloud_model") or cfg.get("remote_ollama_model") or "",
                "local_station": wifi_manager.is_local_or_lan_request(self.client_address[0], self.headers),
            })
            return

        if path == "/api/books":
            self._send_json({"books": torah_db.list_books()})
            return

        if path == "/api/chapter":
            book = qs.get("book", ["Genesis"])[0]
            try:
                ch = int(qs.get("chapter", ["1"])[0])
            except ValueError:
                ch = 1
            self._send_json(torah_db.get_chapter(book, ch))
            return

        if path == "/api/commentary":
            book = qs.get("book", ["Genesis"])[0]
            try:
                ch = int(qs.get("chapter", ["1"])[0])
                v = int(qs.get("verse", ["1"])[0])
            except ValueError:
                ch, v = 1, 1
            self._send_json({
                "ref": f"{book} {ch}:{v}",
                "commentaries": torah_db.get_verse_commentaries(book, ch, v),
            })
            return

        if path == "/api/search":
            q = qs.get("q", [""])[0]
            self._send_json(torah_db.search_all(q, limit_verses=12, limit_comm=10, limit_docs=6))
            return

        if path == "/api/today":
            day_param = qs.get("day", [None])[0]
            date_param = qs.get("date", [None])[0]
            day_idx = None
            if day_param is not None and str(day_param).strip() != "":
                try:
                    day_idx = int(day_param)
                except ValueError:
                    day_idx = None
            daily = torah_db.get_daily_portion(day_idx, target_date=date_param)
            # Weave Brussels Shabbat times & The Shul (theshul.eu) / Rabbi Michoel events into the scrolling ticker
            try:
                shul_ann = shul_events.get_ticker_announcements()
                if shul_ann:
                    base_t = list(daily.get("ticker_items") or [])
                    merged = []
                    for i, item in enumerate(base_t):
                        merged.append(item)
                        if i in (0, 5, 11, 17) and shul_ann:
                            merged.append(shul_ann.pop(0))
                    merged.extend(shul_ann)
                    daily["ticker_items"] = merged
                daily["shabbat_times"] = shul_events.get_brussels_shabbat_and_holidays()
            except Exception:
                pass
            try:
                p_obj = daily.get("parasha") or {}
                p_key = (p_obj.get("slug") or p_obj.get("en_name") or "").lower().replace(" ", "-")
                p_pres = sanctuary_rich_data.build_presentation("parasha", p_key)
                p_slides = p_pres.get("slides") or []
                chars_s = next((sl.get("characters", []) for sl in p_slides if sl.get("type") == "characters"), [])
                syms_s = next((sl.get("symbols", []) for sl in p_slides if sl.get("type") == "symbols"), [])
                today_s = next((sl.get("points", []) for sl in p_slides if sl.get("type") == "today"), [])
                aliyah_blob = " ".join((sl.get("en_text") or "") for sl in (daily.get("slides") or [])[:5])
                day_vis = sanctuary_rich_data.select_daily_visual_theme(
                    parasha_key=p_key,
                    day_index=daily.get("selected_day_index", 0),
                    date_iso=daily.get("selected_date", ""),
                    primary_art=p_pres.get("art") or "/art/sacred-symbols.jpg",
                    aliyah_text=aliyah_blob,
                )
                daily["rich"] = {
                    "art": day_vis["art"],
                    "art_caption": day_vis.get("art_caption", ""),
                    "day_mood": day_vis["day_mood"],
                    "day_accent": day_vis["day_accent"],
                    "day_glow": day_vis["day_glow"],
                    "day_border": day_vis["day_border"],
                    "characters": [{"slug": c.get("slug", ""), "name": c.get("name", ""), "he_name": c.get("he_name", "")} for c in chars_s[:3]],
                    "symbols": [{"slug": s.get("slug", ""), "name": s.get("name", ""), "he_name": s.get("he_name", "")} for s in syms_s[:3]],
                    "today_points": today_s[:2],
                }
                daily["show_extras"] = sanctuary_rich_data.get_handsfree_show_extras(p_key)
                # Weave Today's Temple Psalm (Shir Shel Yom) + Month Chronicle right into show_extras!
                try:
                    lit = sacred_liturgy.get_today_liturgy()
                    daily["show_extras"]["daily_psalm"] = {
                        "day_en": lit["shir_shel_yom"]["day_en"],
                        "chapter": lit["shir_shel_yom"]["chapter"],
                        "title": lit["shir_shel_yom"]["title"],
                        "temple_history": lit["shir_shel_yom"]["temple_history"],
                        "prominent_note": lit["shir_shel_yom"]["prominent_note"],
                        "monthly_label": lit["monthly_tehillim"]["label"],
                    }
                    daily["show_extras"]["month_chronicle"] = lit["month_chronicle"]
                except Exception:
                    pass
                # Tag each slide with cute cast/angel badges AND strictly zero-repeat museum illustrations!
                for sl in (daily.get("slides") or []):
                    sl["cast_badges"] = sanctuary_rich_data.detect_verse_cast(sl.get("en_text", "") + " " + sl.get("commentary", ""))
                sanctuary_rich_data.assign_unique_slide_illustrations(
                    daily.get("slides") or [],
                    parasha_key=p_key,
                    day_index=daily.get("selected_day_index", 0),
                    primary_art=day_vis["art"],
                )
                daily["art_catalog"] = sanctuary_rich_data.ART_CAPTIONS
                daily["art_gallery"] = sanctuary_rich_data.get_parasha_safe_gallery(p_key)
                daily["art_explanations"] = art_explanations.get_all_art_explanations()
            except Exception:
                pass
            try:
                cel = sacred_astronomy.get_sacred_moment()
                daily["celestial"] = {
                    "hebrew_date": cel["hebrew_date"],
                    "after_sunset": cel["after_sunset"],
                    "shabbat_mode": cel["shabbat_mode"],
                    "is_shabbat": cel["is_shabbat"],
                    "watch": cel["watch"],
                    "sun": cel["sun"],
                    "moon": cel["moon"],
                    "next_zman": cel["next_zman"],
                    "location": cel["location"],
                }
                # Weave live Celestial & Lunar sky note into scrolling ticker
                m = cel["moon"]
                nz = cel.get("next_zman") or {}
                cel_line = f"{m['emoji']} {cel['hebrew_date']['en_str']} ({cel['hebrew_date']['he_str']}) · Moon {m['illumination_pct']}% {m['phase_en']} (Alt {m['altitude_deg']:+.0f}° {m['compass']}, Rise {m['moonrise']})"
                if nz:
                    cel_line += f" · Next Zman: {nz['name']} {nz['time']} (in {nz['countdown']})"
                t_items = list(daily.get("ticker_items") or [])
                t_items.insert(min(2, len(t_items)), cel_line)
                daily["ticker_items"] = t_items
            except Exception:
                pass
            self._send_json(daily)
            return

        if path == "/api/celestial":
            cfg = ai_engine.load_config()
            snap = sacred_astronomy.get_sacred_moment()
            snap["city_presets"] = sacred_astronomy.CITY_PRESETS
            snap["os_color_temp_sync"] = cfg.get("os_color_temp_sync", True)
            # Attach real verbatim Daily Pirkei Avot Wisdom from local SQLite corpus!
            try:
                with torah_db.get_conn() as conn:
                    avot = conn.execute("SELECT ref, en_text, he_text FROM commentaries WHERE commentator = 'Pirkei Avot' ORDER BY id").fetchall()
                if avot:
                    doy = int(snap["timestamp_iso"][8:10]) + int(snap["timestamp_iso"][5:7]) * 31
                    pick = dict(avot[doy % len(avot)])
                    snap["daily_pirkei_avot"] = pick
            except Exception:
                pass
            self._send_json(snap)
            return

        if path == "/api/scribe/status":
            self._send_json(torah_scribe.get_scribe_status())
            return

        if path == "/api/scribe/dreams":
            lim = int(qs.get("limit", ["8"])[0] or 8)
            self._send_json(torah_scribe.get_dreams_and_facts(limit=max(1, min(lim, 25))))
            return

        if path == "/api/shul/events":
            force_ics = qs.get("refresh", ["0"])[0] == "1"
            self._send_json(shul_events.list_events(force_ics=force_ics))
            return

        if path == "/api/shul/mailing":
            self._send_json(shul_events.generate_weekly_mailing())
            return

        if path == "/api/chabad/sources":
            p_name = (qs.get("parasha", [""])[0] or "").strip()
            force = qs.get("refresh", ["0"])[0] == "1"
            self._send_json(chabad_sources.get_chabad_and_shul_sources(parasha_name=p_name, force_refresh=force))
            return

        if path == "/api/campaigns/types":
            self._send_json({
                "types": list(shul_campaigns.CAMPAIGN_TYPES.values()),
                "shabbat_guard": shul_campaigns.is_shabbat_or_yomtov_now(),
                "subscribers_count": len(shul_events.list_subscribers()),
            })
            return

        if path == "/api/campaigns/preview":
            ctype = (qs.get("type", ["pre_shabbos"])[0] or "pre_shabbos").strip()
            lang = (qs.get("lang", ["en"])[0] or "en").strip()
            title = qs.get("title", [""])[0]
            body_txt = qs.get("body", [""])[0]
            cta_lbl = qs.get("cta_label", [""])[0]
            cta_url = qs.get("cta_url", [""])[0]
            self._send_json(shul_campaigns.compose_campaign(
                campaign_type=ctype,
                lang=lang,
                custom_title=title,
                custom_body=body_txt,
                custom_cta_label=cta_lbl,
                custom_cta_url=cta_url,
            ))
            return

        if path == "/api/campaigns/history":
            self._send_json({"history": shul_campaigns.list_campaign_history(20)})
            return

        if path == "/api/shul/subscribers":
            self._send_json({"subscribers": shul_events.list_subscribers()})
            return

        if path == "/api/shul/subscribers.csv":
            csv_bytes = shul_events.export_subscribers_csv().encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/csv; charset=utf-8")
            self.send_header("Content-Disposition", 'attachment; filename="theshul-mailing-subscribers.csv"')
            self.send_header("Content-Length", str(len(csv_bytes)))
            self.end_headers()
            self.wfile.write(csv_bytes)
            return

        if path == "/api/parasha":
            slug = qs.get("slug", [""])[0].strip()
            if slug:
                all_p = torah_db.list_parashiyot()
                match = next((p for p in all_p if p["slug"] == slug or p["en_name"].lower() == slug.lower()), None)
                if match:
                    match["verses_preview"] = torah_db.get_parasha_verses(match, max_verses=60)
                    self._send_json({"current": match, "all": all_p})
                    return
            self._send_json({
                "current": torah_db.get_weekly_parasha(),
                "all": torah_db.list_parashiyot(),
            })
            return

        if path == "/api/documents":
            cat = qs.get("category", [None])[0]
            docs = torah_db.list_documents(cat)
            for d in docs:
                if d.get("category") == "story":
                    d["enrichment"] = sanctuary_rich_data.get_story_enrichment(d["slug"])
            self._send_json({"documents": docs})
            return

        if path == "/api/document":
            slug = qs.get("slug", [""])[0]
            doc = torah_db.get_document(slug)
            if not doc:
                self._send_json({"error": "Not found"}, status=404)
                return
            if doc.get("category") == "story":
                doc["enrichment"] = sanctuary_rich_data.get_story_enrichment(doc["slug"])
            self._send_json({"document": doc})
            return

        if path == "/api/config":
            cfg = ai_engine.load_config()
            safe = dict(cfg)
            for secret_key in ("cloud_api_key", "mailing_api_key", "smtp_password"):
                val = str(safe.get(secret_key, "") or "")
                safe[f"{secret_key}_set"] = bool(val)
                safe[secret_key] = (val[:6] + "..." + val[-4:]) if len(val) > 12 else ("***" if val else "")
            self._send_json({"config": safe})
            return

        if path == "/api/system/wifi":
            if not wifi_manager.is_local_or_lan_request(self.client_address[0], self.headers):
                self._send_json({"available": False, "local_only": True}, status=403)
                return
            rescan = qs.get("rescan", ["0"])[0] == "1"
            self._send_json(wifi_manager.get_wifi_status(rescan=rescan))
            return

        if path == "/api/system/ollama/models":
            if not wifi_manager.is_local_or_lan_request(self.client_address[0], self.headers):
                self._send_json({"ok": False, "error": "Local kiosk only."}, status=403)
                return
            target_url = (qs.get("url", [""])[0] or "").strip() or ai_engine.load_config().get("ollama_url", "http://127.0.0.1:11434")
            self._send_json(ai_engine.list_ollama_models(target_url))
            return

        if path == "/api/auth/openrouter/start":
            if not wifi_manager.is_local_or_lan_request(self.client_address[0], self.headers):
                self._send_json({"ok": False, "error": "OAuth sign-in is only permitted locally on the Shul.OS station."}, status=403)
                return
            verifier = base64.urlsafe_b64encode(secrets.token_bytes(48)).decode("ascii").rstrip("=")
            challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode("ascii")).digest()).decode("ascii").rstrip("=")
            _OPENROUTER_PKCE["verifier"] = verifier
            _OPENROUTER_PKCE["ts"] = time.time()
            host_hdr = self.headers.get("Host") or f"127.0.0.1:{PORT}"
            scheme = "https" if self.headers.get("X-Forwarded-Proto") == "https" else "http"
            cb_url = f"{scheme}://{host_hdr}/api/auth/openrouter/callback"
            auth_url = (
                "https://openrouter.ai/auth?"
                + urllib.parse.urlencode({
                    "callback_url": cb_url,
                    "code_challenge": challenge,
                    "code_challenge_method": "S256",
                })
            )
            self.send_response(302)
            self.send_header("Location", auth_url)
            self.end_headers()
            return

        if path == "/api/auth/openrouter/callback":
            if not wifi_manager.is_local_or_lan_request(self.client_address[0], self.headers):
                self._send_json({"ok": False, "error": "Local kiosk only."}, status=403)
                return
            code = (qs.get("code", [""])[0] or "").strip()
            verifier = _OPENROUTER_PKCE.get("verifier", "")
            if not code or not verifier:
                self._send_html(
                    "<html><body style='background:#081020;color:#f3d796;font-family:sans-serif;padding:40px;text-align:center;'>"
                    "<h2>⚠️ OpenRouter OAuth Code Missing or Expired</h2>"
                    "<p>Please close this tab or return to Shul.OS Settings and click Sign in with OpenRouter again.</p>"
                    "<p><a href='/?tab=settings' style='color:#60a5fa;'>← Return to Shul.OS Settings</a></p></body></html>",
                    status=400,
                )
                return
            try:
                req = urllib.request.Request(
                    "https://openrouter.ai/api/v1/auth/keys",
                    data=json.dumps({
                        "code": code,
                        "code_verifier": verifier,
                        "code_challenge_method": "S256",
                    }).encode("utf-8"),
                    headers={"Content-Type": "application/json"},
                )
                with urllib.request.urlopen(req, timeout=20) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                api_key = (data.get("key") or "").strip()
                if not api_key:
                    raise RuntimeError("OpenRouter did not return an API key.")
                cur_cfg = ai_engine.load_config()
                updates = {
                    "cloud_provider": "openrouter",
                    "cloud_api_key": api_key,
                }
                if not (cur_cfg.get("cloud_model") or "").strip():
                    updates["cloud_model"] = "google/gemini-2.5-flash"
                ai_engine.save_config(updates)
                _OPENROUTER_PKCE["verifier"] = ""
                self._send_html(
                    "<html><head><meta http-equiv='refresh' content='1.5;url=/?tab=settings&openrouter=connected'></head>"
                    "<body style='background:#081020;color:#e8dfd0;font-family:sans-serif;padding:48px;text-align:center;'>"
                    "<h1 style='color:#e4bc69;'>✅ Connected to OpenRouter!</h1>"
                    "<p>Your Shul.OS station is now authorized with OpenRouter OAuth (saved locally with 0600 permissions).</p>"
                    "<p>Returning to Shul.OS Settings...</p>"
                    "<p><a href='/?tab=settings&openrouter=connected' style='color:#60a5fa;'>Continue to Shul.OS →</a></p>"
                    "</body></html>"
                )
            except Exception as e:
                self._send_html(
                    f"<html><body style='background:#081020;color:#f87171;font-family:sans-serif;padding:40px;text-align:center;'>"
                    f"<h2>⚠️ OpenRouter OAuth Exchange Failed</h2><p>{e}</p>"
                    f"<p><a href='/?tab=settings' style='color:#60a5fa;'>← Return to Shul.OS Settings</a></p></body></html>",
                    status=500,
                )
            return

        self.send_error(404, "Not Found")

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        if path == "/api/shul/events":
            body = self._read_json_body()
            try:
                ev = shul_events.add_event(body)
                self._send_json({"ok": True, "event": ev})
            except Exception as e:
                self._send_json({"error": str(e)}, status=400)
            return

        if path == "/api/shul/subscribe":
            body = self._read_json_body()
            try:
                res = shul_events.add_subscriber(body.get("name", ""), body.get("email", ""), body.get("interests", ""))
                self._send_json(res)
            except Exception as e:
                self._send_json({"error": str(e)}, status=400)
            return

        if path == "/api/give/items":
            body = self._read_json_body()
            try:
                it = community_hub.add_sponsorship_item(body)
                self._send_json({"ok": True, "item": it})
            except Exception as e:
                self._send_json({"error": str(e)}, status=400)
            return

        if path == "/api/give/pledge":
            body = self._read_json_body()
            try:
                res = community_hub.record_pledge(body)
                self._send_json(res)
            except Exception as e:
                self._send_json({"error": str(e)}, status=400)
            return

        if path == "/api/connect/message":
            body = self._read_json_body()
            try:
                res = community_hub.record_visitor_message(body)
                self._send_json(res)
            except Exception as e:
                self._send_json({"error": str(e)}, status=400)
            return

        if path == "/api/syndication/transmit":
            body = self._read_json_body()
            res = community_hub.transmit_all_channels(
                channels=body.get("channels"),
                request_host=self.headers.get("Host", ""),
            )
            self._send_json(res)
            return

        if path == "/api/shul/mailing/push":
            cfg = ai_engine.load_config()
            hook = (cfg.get("mailing_webhook_url") or "").strip()
            if not hook:
                self._send_json({"error": "No Mailing Webhook URL configured in Library & Settings yet."}, status=400)
                return
            mailing = shul_events.generate_weekly_mailing()
            try:
                req = urllib.request.Request(
                    hook,
                    data=json.dumps({"type": "weekly_shul_mailing", **mailing}).encode("utf-8"),
                    headers={"Content-Type": "application/json", "User-Agent": "TorahSanctuary/1.0"},
                )
                with urllib.request.urlopen(req, timeout=10) as r:
                    status_code = r.status
                self._send_json({"ok": True, "webhook_status": status_code, "subject": mailing["subject"]})
            except Exception as e:
                self._send_json({"error": f"Webhook push failed: {e}"}, status=502)
            return

        if path == "/api/broadcast/start":
            body = self._read_json_body()
            cfg = ai_engine.load_config()
            cam_u = (body.get("camera_feed_url") or cfg.get("mesh_camera_url") or "").strip()
            st = broadcast_hub.start_broadcast(
                deck_kind=(body.get("kind") or "parasha").strip(),
                deck_slug=(body.get("slug") or "").strip(),
                slide_idx=int(body.get("slide_idx") or 0),
                public_tunnel=bool(body.get("public_tunnel", True)),
                port=PORT,
                camera_feed_url=cam_u,
                network_scope=(body.get("network_scope") or "local").strip(),
            )
            self._send_json({"ok": True, "broadcast": st})
            return

        if path == "/api/mesh/nodes":
            body = self._read_json_body()
            try:
                res = shul_mesh.add_or_update_node(body)
                self._send_json(res)
            except Exception as e:
                self._send_json({"error": str(e)}, status=400)
            return

        if path == "/api/mesh/nodes/delete":
            body = self._read_json_body()
            try:
                res = shul_mesh.delete_node(int(body.get("id") or 0))
                self._send_json(res)
            except Exception as e:
                self._send_json({"error": str(e)}, status=400)
            return

        if path == "/api/mesh/broadcast":
            body = self._read_json_body()
            try:
                res = shul_mesh.broadcast_to_mesh(body)
                self._send_json(res)
            except Exception as e:
                self._send_json({"error": str(e)}, status=400)
            return

        if path == "/api/mesh/receive":
            body = self._read_json_body()
            try:
                res = shul_mesh.receive_mesh_signal(body)
                self._send_json(res)
            except Exception as e:
                self._send_json({"error": str(e)}, status=400)
            return

        if path == "/api/mesh/incoming/dismiss":
            self._send_json(shul_mesh.dismiss_incoming())
            return

        if path == "/api/broadcast/sync":
            body = self._read_json_body()
            st = broadcast_hub.sync_broadcast(
                deck_kind=body.get("kind"),
                deck_slug=body.get("slug"),
                slide_idx=body.get("slide_idx"),
            )
            self._send_json({"ok": True, "broadcast": st})
            return

        if path == "/api/broadcast/stop":
            st = broadcast_hub.stop_broadcast()
            self._send_json({"ok": True, "broadcast": st})
            return

        if path == "/api/scribe/run":
            body = self._read_json_body()
            mission = (body.get("mission") or "").strip()
            cmd = ["python3", str(BASE_DIR / "torah_scribe.py"), "--force"]
            if mission and mission in ("ingest_commentary", "enrich_parasha", "enrich_tanakh_book", "daily_website_sync", "dream_inference"):
                cmd.append(f"--mission={mission}")
            subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            self._send_json({"ok": True, "started": True, "mission": mission or "auto"})
            return

        if path == "/api/scribe/sync-website":
            cmd = ["python3", str(BASE_DIR / "torah_scribe.py"), "--force", "--mission=daily_website_sync"]
            subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            self._send_json({"ok": True, "started": True, "mission": "daily_website_sync"})
            return

        if path == "/api/scribe/dream-now":
            cmd = ["python3", str(BASE_DIR / "torah_scribe.py"), "--force", "--mission=dream_inference"]
            subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            self._send_json({"ok": True, "started": True, "mission": "dream_inference"})
            return

        if path == "/api/campaigns/send":
            body = self._read_json_body()
            res = shul_campaigns.dispatch_campaign(
                campaign_type=(body.get("campaign_type") or "pre_shabbos").strip(),
                lang=(body.get("lang") or "en").strip(),
                channels=body.get("channels"),
                test_email=(body.get("test_email") or "").strip(),
                custom_title=(body.get("custom_title") or "").strip(),
                custom_body=(body.get("custom_body") or "").strip(),
                custom_cta_label=(body.get("custom_cta_label") or "").strip(),
                custom_cta_url=(body.get("custom_cta_url") or "").strip(),
                force_ignore_shabbat=bool(body.get("force_ignore_shabbat", False)),
            )
            self._send_json(res, status=200 if res.get("ok") else (423 if res.get("blocked_by_shabbat") else 400))
            return

        if path == "/api/campaigns/run-scheduled":
            self._send_json(shul_campaigns.run_scheduled_automations())
            return

        if path == "/api/config":
            body = self._read_json_body()
            # Keep existing secrets if masked or placeholder passed
            for secret_key in ("cloud_api_key", "mailing_api_key", "smtp_password"):
                if secret_key in body and ("..." in str(body[secret_key]) or body[secret_key] == "***"):
                    body.pop(secret_key, None)
            cfg = ai_engine.save_config(body)
            try:
                shul_mesh.ensure_self_node(port=PORT)
            except Exception:
                pass
            # Trigger OS celestial rhythm sync cleanly in background
            try:
                daemon_py = BASE_DIR / "sacred-os-daemon.py"
                if daemon_py.exists():
                    subprocess.Popen(["python3", str(daemon_py), "--quiet"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            except Exception:
                pass
            self._send_json({"ok": True, "synagogue_name": cfg.get("synagogue_name"), "cloud_provider": cfg.get("cloud_provider")})
            return

        if path == "/api/dedications":
            body = self._read_json_body()
            try:
                self._send_json(community_hub.add_dedication(body))
            except Exception as e:
                self._send_json({"error": str(e)}, status=400)
            return

        if path == "/api/system/update-now":
            body = self._read_json_body()
            force = bool(body.get("force", False))
            self._send_json(shul_updater.apply_update(force=force, restart_service=True))
            return

        if path == "/api/system/wifi/connect":
            if not wifi_manager.is_local_or_lan_request(self.client_address[0], self.headers):
                self._send_json({"ok": False, "error": "Wi-Fi management is only available locally on the Shul.OS station."}, status=403)
                return
            body = self._read_json_body()
            res = wifi_manager.connect_wifi(body.get("ssid", ""), body.get("password", ""))
            self._send_json(res, status=200 if res.get("ok") else 400)
            return

        if path == "/api/system/wifi/disconnect":
            if not wifi_manager.is_local_or_lan_request(self.client_address[0], self.headers):
                self._send_json({"ok": False, "error": "Local kiosk only."}, status=403)
                return
            self._send_json(wifi_manager.disconnect_wifi())
            return

        if path == "/api/system/wifi/forget":
            if not wifi_manager.is_local_or_lan_request(self.client_address[0], self.headers):
                self._send_json({"ok": False, "error": "Local kiosk only."}, status=403)
                return
            body = self._read_json_body()
            self._send_json(wifi_manager.forget_wifi(body.get("ssid", "")))
            return

        if path == "/api/system/terminal":
            if not wifi_manager.is_local_or_lan_request(self.client_address[0], self.headers):
                self._send_json({"ok": False, "error": "Local kiosk only."}, status=403)
                return
            res = _launch_local_terminal()
            self._send_json(res, status=200 if res.get("ok") else 500)
            return

        if path == "/api/system/service/restart":
            if not wifi_manager.is_local_or_lan_request(self.client_address[0], self.headers):
                self._send_json({"ok": False, "error": "Local kiosk only."}, status=403)
                return
            def _do_restart():
                time.sleep(0.6)
                try:
                    subprocess.Popen(["systemctl", "--user", "restart", "torah-sanctuary.service"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                except Exception:
                    pass
            threading.Thread(target=_do_restart, daemon=True).start()
            self._send_json({"ok": True, "message": "Restarting Shul.OS service..."})
            return

        if path == "/api/ai/test":
            if not wifi_manager.is_local_or_lan_request(self.client_address[0], self.headers):
                self._send_json({"ok": False, "error": "Local kiosk only."}, status=403)
                return
            body = self._read_json_body()
            self._send_json(ai_engine.test_ai_connection(body if isinstance(body, dict) else None))
            return

        if path == "/api/ask":
            body = self._read_json_body()
            q = (body.get("question") or "").strip()
            mode = (body.get("mode") or "all").strip().lower()
            history = body.get("history") or []
            if not q:
                self._send_json({"error": "Empty question"}, status=400)
                return
            self._send_json(ai_engine.ask_sync(q, mode=mode, history=history))
            return

        if path == "/api/ask/stream":
            body = self._read_json_body()
            q = (body.get("question") or "").strip()
            mode = (body.get("mode") or "all").strip().lower()
            history = body.get("history") or []
            if not q:
                self._send_json({"error": "Empty question"}, status=400)
                return
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream; charset=utf-8")
            self.send_header("Cache-Control", "no-cache")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Connection", "close")
            self.end_headers()
            try:
                for ev in ai_engine.stream_answer(q, mode=mode, history=history):
                    chunk = f"data: {json.dumps(ev, ensure_ascii=False)}\n\n".encode("utf-8")
                    self.wfile.write(chunk)
                    self.wfile.flush()
            except (BrokenPipeError, ConnectionResetError):
                pass
            except Exception as e:
                try:
                    err_ev = f"data: {json.dumps({'type': 'error', 'message': str(e)})}\n\n".encode("utf-8")
                    self.wfile.write(err_ev)
                    self.wfile.flush()
                except Exception:
                    pass
            return

        if path == "/api/tts":
            body = self._read_json_body()
            txt = (body.get("text") or "").strip()[:2600]
            cfg = ai_engine.load_config()
            prof = (body.get("profile") or cfg.get("voice_profile") or "grand_narrator").strip()
            lang = (body.get("lang") or "auto").strip()
            pace = (body.get("pace") or "normal").strip()
            if not txt:
                self._send_json({"error": "No text"}, status=400)
                return
            try:
                audio_bytes, ctype = voice_engine.synthesize_audio(txt, profile=prof, lang=lang, pace=pace)
                self.send_response(200)
                self.send_header("Content-Type", ctype)
                self.send_header("Access-Control-Allow-Origin", "*")
                self.send_header("Content-Length", str(len(audio_bytes)))
                self.end_headers()
                self.wfile.write(audio_bytes)
            except Exception as e:
                self._send_json({"error": f"TTS unavailable: {e}"}, status=500)
            return

        if path == "/api/stt":
            try:
                length = int(self.headers.get("Content-Length", "0"))
                raw_audio = self.rfile.read(min(length, 15 * 1024 * 1024))
                ctype = (self.headers.get("Content-Type") or "").lower()
                suffix = ".ogg" if "ogg" in ctype else (".wav" if "wav" in ctype else ".webm")
                text = voice_engine.transcribe_audio(raw_audio, suffix=suffix)
                self._send_json({"ok": True, "text": text})
            except Exception as e:
                self._send_json({"ok": False, "error": str(e)}, status=500)
            return

        self.send_error(404, "Not Found")


def main():
    try:
        sacred_books.index_into_db()
    except Exception:
        pass
    broadcast_hub.start_tunnel_watchdog(port=PORT)
    srv = ThreadedHTTPServer((HOST, PORT), TorahHandler)
    print(f"Torah Sanctuary listening on http://{HOST}:{PORT}", flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()


if __name__ == "__main__":
    main()
