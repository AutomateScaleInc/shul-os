#!/usr/bin/env python3
"""Shul.OS — Local Appliance Wi-Fi & Network Manager (nmcli, zero pip dependencies).

Allows connecting a standalone Shul.OS kiosk directly to synagogue Wi-Fi from inside
fullscreen Shul.OS without touching Linux CLI or exiting kiosk mode.
Only permitted from local/LAN/Tailscale requests (never exposed to public tunnel viewers).
"""
from __future__ import annotations

import ipaddress
import shutil
import subprocess
from typing import Any, Dict, List


def is_local_or_lan_request(client_ip: str, headers: Any = None) -> bool:
    """Allow Wi-Fi management ONLY on the kiosk itself (127.0.0.1), LAN, or Tailscale — NEVER via public Cloudflare tunnel."""
    if headers:
        # Cloudflare Tunnel sets CF-Connecting-IP / X-Forwarded-For for external internet visitors
        if headers.get("CF-Connecting-IP") or headers.get("Cf-Connecting-Ip"):
            return False
    ip_s = (client_ip or "").strip().split("%")[0]
    if ip_s in ("127.0.0.1", "::1", "localhost"):
        return True
    try:
        addr = ipaddress.ip_address(ip_s)
        if addr.is_loopback or addr.is_private:
            return True
        # Tailscale CGNAT range 100.64.0.0/10
        if isinstance(addr, ipaddress.IPv4Address) and addr in ipaddress.IPv4Network("100.64.0.0/10"):
            return True
    except Exception:
        return False
    return False


def _run_nmcli(args: List[str], timeout: int = 12) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["nmcli"] + args,
        capture_output=True,
        text=True,
        timeout=timeout,
        shell=False,
    )


def _split_terse(line: str) -> List[str]:
    """Split nmcli -t colon-separated fields while respecting escaped '\\:'."""
    out: List[str] = []
    cur: List[str] = []
    esc = False
    for ch in line:
        if esc:
            cur.append(ch)
            esc = False
        elif ch == "\\":
            esc = True
        elif ch == ":":
            out.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
    out.append("".join(cur))
    return out


def _get_saved_wifi_ssids() -> set:
    try:
        res = _run_nmcli(["-t", "-f", "NAME,TYPE", "connection", "show"], timeout=5)
        if res.returncode != 0:
            return set()
        saved = set()
        for ln in res.stdout.splitlines():
            parts = _split_terse(ln)
            if len(parts) >= 2 and "wireless" in parts[1]:
                saved.add(parts[0])
        return saved
    except Exception:
        return set()


def get_wifi_status(rescan: bool = False) -> Dict[str, Any]:
    if not shutil.which("nmcli"):
        return {"available": False, "error": "NetworkManager (nmcli) not available on this host."}

    # Ensure Wi-Fi radio is awake when user checks Wi-Fi
    radio_on = True
    try:
        rad = _run_nmcli(["radio", "wifi"], timeout=4)
        if rad.returncode == 0 and rad.stdout.strip().lower() != "enabled":
            _run_nmcli(["radio", "wifi", "on"], timeout=5)
            rad2 = _run_nmcli(["radio", "wifi"], timeout=4)
            radio_on = rad2.stdout.strip().lower() == "enabled"
    except Exception:
        pass

    wifi_dev = ""
    wifi_state = "unavailable"
    wifi_ssid = ""
    wifi_ip = ""
    eth_connected = False
    eth_ip = ""

    try:
        devs = _run_nmcli(["-t", "-f", "DEVICE,TYPE,STATE,CONNECTION", "dev", "status"], timeout=5)
        for ln in devs.stdout.splitlines():
            parts = _split_terse(ln)
            if len(parts) < 4:
                continue
            dev, dtype, st, conn = parts[0], parts[1], parts[2], parts[3]
            if dtype == "wifi" and not wifi_dev:
                wifi_dev = dev
                wifi_state = st
                if st == "connected":
                    wifi_ssid = conn
            elif dtype == "ethernet" and st == "connected":
                eth_connected = True
                ip_r = _run_nmcli(["-t", "-f", "IP4.ADDRESS", "dev", "show", dev], timeout=4)
                for iln in ip_r.stdout.splitlines():
                    if ":" in iln:
                        eth_ip = iln.split(":", 1)[1].split("/")[0].strip()
                        break
        if wifi_dev and wifi_state == "connected":
            ip_r = _run_nmcli(["-t", "-f", "IP4.ADDRESS", "dev", "show", wifi_dev], timeout=4)
            for iln in ip_r.stdout.splitlines():
                if ":" in iln:
                    wifi_ip = iln.split(":", 1)[1].split("/")[0].strip()
                    break
    except Exception:
        pass

    saved_ssids = _get_saved_wifi_ssids()
    networks_by_ssid: Dict[str, Dict[str, Any]] = {}
    try:
        args = ["-t", "-f", "IN-USE,SSID,SIGNAL,SECURITY", "dev", "wifi", "list"]
        if rescan:
            args += ["--rescan", "yes"]
        scan = _run_nmcli(args, timeout=14 if rescan else 6)
        if scan.returncode == 0:
            for ln in scan.stdout.splitlines():
                parts = _split_terse(ln)
                if len(parts) < 4:
                    continue
                in_use = parts[0].strip() == "*"
                ssid = parts[1].strip()
                if not ssid:
                    continue
                try:
                    sig = int(parts[2].strip() or "0")
                except Exception:
                    sig = 0
                sec = parts[3].strip()
                prev = networks_by_ssid.get(ssid)
                if not prev or in_use or sig > prev["signal"]:
                    networks_by_ssid[ssid] = {
                        "ssid": ssid,
                        "signal": sig,
                        "security": sec or "Open",
                        "open": (sec == "" or sec == "--"),
                        "in_use": in_use or (prev["in_use"] if prev else False),
                        "saved": ssid in saved_ssids,
                    }
    except Exception:
        pass

    networks = sorted(networks_by_ssid.values(), key=lambda n: (not n["in_use"], not n["saved"], -n["signal"], n["ssid"].lower()))
    connected = bool(wifi_ssid or eth_connected)
    return {
        "available": True,
        "radio_enabled": radio_on,
        "connected": connected,
        "wifi_device": wifi_dev,
        "wifi_state": wifi_state,
        "wifi_ssid": wifi_ssid,
        "wifi_ip": wifi_ip,
        "ethernet_connected": eth_connected,
        "ethernet_ip": eth_ip,
        "networks": networks,
    }


def connect_wifi(ssid: str, password: str = "") -> Dict[str, Any]:
    ssid = (ssid or "").strip()
    if not ssid:
        return {"ok": False, "error": "Please select or type a Wi-Fi network name (SSID)."}
    if not shutil.which("nmcli"):
        return {"ok": False, "error": "NetworkManager (nmcli) not available."}

    # Wake Wi-Fi radio first
    try:
        _run_nmcli(["radio", "wifi", "on"], timeout=5)
    except Exception:
        pass

    saved = _get_saved_wifi_ssids()
    try:
        if not password and ssid in saved:
            res = _run_nmcli(["connection", "up", "id", ssid], timeout=25)
        else:
            # Remove stale profile if re-entering password so nmcli doesn't conflict
            if password and ssid in saved:
                _run_nmcli(["connection", "delete", "id", ssid], timeout=8)
            cmd = ["dev", "wifi", "connect", ssid]
            if password:
                cmd += ["password", password]
            res = _run_nmcli(cmd, timeout=28)

        if res.returncode == 0:
            st = get_wifi_status(rescan=False)
            return {
                "ok": True,
                "message": f"Connected to {ssid} ({st.get('wifi_ip') or 'IP assigned'}) — saved for automatic reconnect!",
                "status": st,
            }
        err = (res.stderr or res.stdout or "Could not connect to Wi-Fi.").strip()
        if "Secrets were required" in err or "802-11-wireless-security" in err:
            err = "Incorrect Wi-Fi password or security key. Please double-check and try again."
        return {"ok": False, "error": err}
    except subprocess.TimeoutExpired:
        return {"ok": False, "error": "Connection timed out — please verify password and signal strength."}
    except Exception as e:
        return {"ok": False, "error": str(e)}


def disconnect_wifi() -> Dict[str, Any]:
    st = get_wifi_status(rescan=False)
    dev = st.get("wifi_device") or "wlp2s0"
    try:
        res = _run_nmcli(["dev", "disconnect", dev], timeout=10)
        return {"ok": res.returncode == 0, "message": "Wi-Fi disconnected." if res.returncode == 0 else (res.stderr or "Disconnect failed.")}
    except Exception as e:
        return {"ok": False, "error": str(e)}


def forget_wifi(ssid: str) -> Dict[str, Any]:
    ssid = (ssid or "").strip()
    if not ssid:
        return {"ok": False, "error": "Missing SSID."}
    try:
        res = _run_nmcli(["connection", "delete", "id", ssid], timeout=10)
        return {"ok": res.returncode == 0, "message": f"Forgot saved network '{ssid}'." if res.returncode == 0 else (res.stderr or "Could not forget network.")}
    except Exception as e:
        return {"ok": False, "error": str(e)}
