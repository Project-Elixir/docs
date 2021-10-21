#!/usr/bin/env python3
"""Auto-refreshes Project Elixir Expressive Stat Pill SVGs in src/btns/."""
import json
import math
import re
import urllib.request
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

BTNS_DIR = Path(__file__).resolve().parent.parent / "src" / "btns"

STAT_ICONS = {
    "monthly": "M19,9H15V3H9V9H5L12,16L19,9ZM5,18V20H19V18H5Z",
    "total": "M19.35,10.04C18.67,6.59 15.64,4 12,4C9.11,4 6.6,5.64 5.35,8.04C2.34,8.36 0,10.91 0,14C0,17.31 2.69,20 6,20H19C21.76,20 24,17.76 24,15C24,12.36 21.95,10.22 19.35,10.04ZM17,13L12,18L7,13H10V9H14V13H17Z",
    "views": "M12,4.5C7,4.5 2.73,7.61 1,12C2.73,16.39 7,19.5 12,19.5C17,19.5 21.27,16.39 23,12C21.27,7.61 17,4.5 12,4.5ZM12,17C9.24,17 7,14.76 7,12C7,9.24 9.24,7 12,7C14.76,7 17,9.24 17,12C17,14.76 14.76,17 12,17ZM12,9C10.34,9 9,10.34 9,12C9,13.66 10.34,15 12,15C13.66,15 15,13.66 15,12C15,10.34 13.66,9 12,9Z",
}

STAT_TONES = {
    "ocean": {
        "l_bg": "#E7F1FC", "l_bd": "#C3DCF7", "l_ic_bg": "#CBE2FC", "l_lbl": "#1E4675",
        "l_val_bg": "#1A5699", "l_val_fg": "#FFFFFF",
        "d_bg": "#182433", "d_bd": "#2F4663", "d_ic_bg": "#224B7D", "d_lbl": "#BDD8FA",
        "d_val_bg": "#2E69B0", "d_val_fg": "#F5F9FF",
    },
    "emerald": {
        "l_bg": "#E4F6ED", "l_bd": "#BCE4D0", "l_ic_bg": "#C5EDD9", "l_lbl": "#134B34",
        "l_val_bg": "#1B6B49", "l_val_fg": "#FFFFFF",
        "d_bg": "#162922", "d_bd": "#2B4D3F", "d_ic_bg": "#1D573F", "d_lbl": "#B8EBD4",
        "d_val_bg": "#257855", "d_val_fg": "#F3FFF9",
    },
    "coral": {
        "l_bg": "#FCECE6", "l_bd": "#F2CEC0", "l_ic_bg": "#FCD9CC", "l_lbl": "#6B2412",
        "l_val_bg": "#B85334", "l_val_fg": "#FFFFFF",
        "d_bg": "#2E1E1A", "d_bd": "#57362D", "d_ic_bg": "#6E3020", "d_lbl": "#FFD7C9",
        "d_val_bg": "#C95E3D", "d_val_fg": "#FFF8F5",
    },
}


def fetch_text(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "ProjectElixir-Stats/1.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return r.read().decode("utf-8", errors="ignore")


def get_shields(url: str) -> str | None:
    try:
        d = json.loads(fetch_text(url))
        m = str(d.get("message") or d.get("value") or "").strip()
        if m and m.lower() not in ("invalid", "error", "inaccessible"):
            return m
    except Exception:
        pass
    return None


def get_views() -> str | None:
    try:
        svg = fetch_text("https://komarev.com/ghpvc/?username=Project-Elixir&style=flat-square")
        ms = re.findall(r">(\d[\d,]{2,})<", svg)
        if ms:
            return ms[-1].strip()
    except Exception:
        pass
    return None


def make_pill(dark: bool, label: str, value: str, icon_key: str, tone_key: str) -> str:
    t = STAT_TONES[tone_key]
    bg, bd = (t["d_bg"], t["d_bd"]) if dark else (t["l_bg"], t["l_bd"])
    ic_bg, lbl_fg = (t["d_ic_bg"], t["d_lbl"]) if dark else (t["l_ic_bg"], t["l_lbl"])
    val_bg, val_fg = (t["d_val_bg"], t["d_val_fg"]) if dark else (t["l_val_bg"], t["l_val_fg"])
    h = 44
    label_w = int(math.ceil(len(label) * 7.6))
    val_pill_x = 46 + label_w + 10
    val_pill_w = max(58, int(math.ceil(len(value) * 8.1 + 24)))
    total_w = val_pill_x + val_pill_w + 8
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w} {h}" width="{total_w}" height="{h}" role="img" aria-label="{escape(label)}: {escape(value)}">\n'
        f'  <rect x="1" y="1" width="{total_w - 2}" height="{h - 2}" rx="21" ry="21" fill="{bg}" stroke="{bd}" stroke-width="1.4" />\n'
        f'  <circle cx="22" cy="22" r="14" fill="{ic_bg}" />\n'
        f'  <g transform="translate(13.6,13.6) scale(0.70)">\n'
        f'    <path fill="{lbl_fg}" d="{STAT_ICONS[icon_key]}" />\n'
        f'  </g>\n'
        f'  <text x="46" y="26.5" font-family="\'Google Sans\',system-ui,-apple-system,Segoe UI,Roboto,sans-serif" font-size="13" font-weight="600" fill="{lbl_fg}">{escape(label)}</text>\n'
        f'  <rect x="{val_pill_x}" y="8" width="{val_pill_w}" height="28" rx="14" ry="14" fill="{val_bg}" />\n'
        f'  <text x="{val_pill_x + val_pill_w / 2:.1f}" y="26.5" text-anchor="middle" font-family="\'Google Sans\',system-ui,-apple-system,Segoe UI,Roboto,sans-serif" font-size="13" font-weight="700" fill="{val_fg}">{escape(value)}</text>\n'
        f'</svg>'
    )
    ET.fromstring(svg)
    return svg.strip() + "\n"


def main():
    BTNS_DIR.mkdir(parents=True, exist_ok=True)
    monthly = get_shields("https://img.shields.io/sourceforge/dm/project-elixir.json")
    total = get_shields("https://img.shields.io/sourceforge/dt/project-elixir.json")
    views = get_views()

    updates = [
        ("stat_monthly", "Monthly", monthly.replace("/month", "/mo") if monthly else None, "monthly", "ocean"),
        ("stat_total", "Downloads", total, "total", "emerald"),
        ("stat_views", "Profile Views", views, "views", "coral"),
    ]
    for bid, lbl, val, ikey, tkey in updates:
        if not val:
            continue
        for dark, sfx in ((True, "dark"), (False, "light")):
            (BTNS_DIR / f"{bid}_{sfx}.svg").write_text(make_pill(dark, lbl, val, ikey, tkey), encoding="utf-8")


if __name__ == "__main__":
    main()
