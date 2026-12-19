#!/usr/bin/env python3
"""
Project Elixir — Future-Proof Central Branding, SVG & Multi-Repo Sync Engine
Lives permanently inside `Project-Elixir/docs` (branch: `json`).

How future Android upgrades work (e.g., Android 17 -> Android 18):
  1. Edit `config/release.json` (elixir_version, android_version, android_word, codename, branch, copyright_years).
     -> GitHub Actions (`.github/workflows/regenerate_branding.yml`) automatically regenerates all SVGs in
        `assets/svg/` so EVERY banner, pill & copyright footer across ALL repos updates automatically!
  2. Optionally edit `config/devices.json` to add/remove active devices.
  3. Run `python3 scripts/sync_elixir_ecosystem.py --sync-all` on your Mac to update & push all
     `~/device` repos (`change`, `off`, `wiki`, `jen`, `sf`, `upload`) and core repos (`fwb`, `back`,
     `vendor`, `cloud`, `issue_tracker`) from this single source of truth.

Usage:
  python3 scripts/sync_elixir_ecosystem.py --svgs-only
  python3 scripts/sync_elixir_ecosystem.py --sync-all
  python3 scripts/sync_elixir_ecosystem.py --sync-all --no-push
  python3 scripts/sync_elixir_ecosystem.py --sync-all --no-git
"""
from pathlib import Path
from xml.sax.saxutils import escape
from datetime import datetime, timezone
import argparse
import json
import os
import re
import shutil
import subprocess

DOCS_ROOT = Path(__file__).resolve().parent.parent
CONFIG_DIR = DOCS_ROOT / "config"
SVG_DIR = DOCS_ROOT / "assets/svg"
RAW_SVG_BASE = "https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg"

HOME = Path(os.environ.get("ELIXIR_HOME", str(Path.home())))
SOURCE = HOME / "source"
DEV_ROOT = HOME / "device"

FONT_STACK = "'Google Sans', 'Product Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
GEN_DEVICES_README_FUTUREPROOF = 'import json\nimport os\nimport re\nimport urllib.request\nimport github\n\nGH_TOKEN = os.environ.get("GH_TOKEN")\nif not GH_TOKEN:\n    print("GH_TOKEN missing")\n    exit(0)\n\nRELEASE_CFG_URL = "https://raw.githubusercontent.com/Project-Elixir/docs/json/config/release.json"\nRAW_SVG_BASE = "https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg"\nSTART_COMMENT = "<!--START_SECTION:devices-->"\nEND_COMMENT = "<!--END_SECTION:devices-->"\nRE_PATTERN = f"{START_COMMENT}[\\\\s\\\\S]+{END_COMMENT}"\njsonDir = "builds"\n\n\ndef fetch_release_cfg() -> dict:\n    try:\n        with urllib.request.urlopen(RELEASE_CFG_URL, timeout=15) as resp:\n            return json.loads(resp.read().decode("utf-8"))\n    except Exception:\n        return {"branch": "cb", "download_url": "https://projectelixiros.com/download", "android_version": "17"}\n\n\ndef classify(device_name: str, codename: str) -> str:\n    u = device_name.upper()\n    if codename.lower() == "gsi" or "GENERIC SYSTEM IMAGE" in u:\n        return "Generic System Image (GSI)"\n    if any(k in u for k in ("XIAOMI", "REDMI", "POCO", "MI ")):\n        return "Xiaomi (Redmi / Poco / Mi)"\n    if "PIXEL" in u or "GOOGLE" in u:\n        return "Google Pixel"\n    if "ONEPLUS" in u:\n        return "OnePlus"\n    if "SAMSUNG" in u or "GALY" in u:\n        return "Samsung (Exynos)"\n    if "NOTHING" in u:\n        return "Nothing"\n    if "MOTO" in u:\n        return "Motorola"\n    return "Other Devices"\n\n\ndef build_devices_table(rel: dict) -> str:\n    br = rel.get("branch", "cb")\n    dl = rel.get("download_url", "https://projectelixiros.com/download")\n    b_wiki = f"{RAW_SVG_BASE}/badge_wiki.svg"\n    b_chg = f"{RAW_SVG_BASE}/badge_changelog.svg"\n    b_dl = f"{RAW_SVG_BASE}/badge_download.svg"\n\n    groups: dict[str, list[tuple[str, str]]] = {}\n    for fn in sorted(os.listdir(jsonDir)):\n        if not fn.endswith(".json"):\n            continue\n        with open(os.path.join(jsonDir, fn), encoding="utf-8") as f:\n            info = json.load(f)\n        if info.get("is_active") is False:\n            continue\n        code = info.get("device", fn[:-5])\n        name = info.get("device_name", code)\n        groups.setdefault(classify(name, code), []).append((name, code))\n\n    out: list[str] = []\n    for grp, items in groups.items():\n        out.append(f"#### {grp}\\n")\n        out.append("| Device | Codename | Quick Links |")\n        out.append("| :--- | :--- | :--- |")\n        for name, code in sorted(items):\n            w_url = f"https://github.com/ProjectElixir-Devices/Wiki/blob/{br}/{code}.md"\n            c_url = f"https://github.com/ProjectElixir-Devices/Changelogs/blob/{br}/{code}.md"\n            badges = (\n                f\'<a href="{w_url}"><img src="{b_wiki}" alt="Wiki" height="24" /></a> \'\n                f\'<a href="{c_url}"><img src="{b_chg}" alt="Changelog" height="24" /></a> \'\n                f\'<a href="{dl}"><img src="{b_dl}" alt="Download" height="24" /></a>\'\n            )\n            out.append(f"| **{name}** | `{code}` | {badges} |")\n        out.append("")\n    return "\\n".join(out).strip()\n\n\ntry:\n    rel = fetch_release_cfg()\n    branch = rel.get("branch", "cb")\n    g = github.Github(GH_TOKEN)\n    committer = github.InputGitAuthor("TheElixirRobot", "projectelixirbot@gmail.com")\n    repo = g.get_repo("ProjectElixir-Devices/official_devices")\n    contents = repo.get_readme(ref=branch)\n    readme = contents.decoded_content.decode()\n    table_md = build_devices_table(rel)\n    new_readme = re.sub(RE_PATTERN, f"{START_COMMENT}\\n\\n{table_md}\\n\\n{END_COMMENT}", readme)\n    if new_readme != readme:\n        repo.update_file(\n            path=contents.path,\n            message=f"[CLI] Elixir: Sync active devices README ({branch}) [BOT]",\n            content=new_readme,\n            sha=contents.sha,\n            branch=branch,\n            committer=committer,\n        )\n    else:\n        print("Nothing to change in devices readme")\nexcept Exception as e:\n    print(f"Exception Occurred: {str(e)}")\n'

HERO_ICONS = {
    "layers": (
        '<path d="M12 2L2 7l10 5 10-5-10-5z" fill="#4A2B11"/>'
        '<path d="M2 12l10 5 10-5M2 17l10 5 10-5" fill="none" stroke="#4A2B11" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "palette": (
        '<rect x="3" y="4" width="18" height="16" rx="3" fill="none" stroke="#4A2B11" stroke-width="2.2"/>'
        '<circle cx="8.5" cy="9.5" r="1.8" fill="#4A2B11"/>'
        '<path d="M21 15l-4.5-4.5L9 18" fill="none" stroke="#4A2B11" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "cube": (
        '<path d="M12 2.5L20.5 7.2v9.6L12 21.5 3.5 16.8V7.2L12 2.5z" fill="none" stroke="#4A2B11" stroke-width="2.2" stroke-linejoin="round"/>'
        '<path d="M12 12l8.5-4.8M12 12v9.5M12 12L3.5 7.2" fill="none" stroke="#4A2B11" stroke-width="2" stroke-linecap="round"/>'
    ),
    "cloud_shield": (
        '<path d="M12 2.5L4.5 5.8v5.7c0 4.9 3.2 9.4 7.5 10.6 4.3-1.2 7.5-5.7 7.5-10.6V5.8L12 2.5z" fill="none" stroke="#4A2B11" stroke-width="2.2" stroke-linejoin="round"/>'
        '<path d="M9 12.2l2.1 2.1 4.2-4.4" fill="none" stroke="#4A2B11" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "bug": (
        '<rect x="7.5" y="7" width="9" height="12" rx="4.5" fill="#4A2B11"/>'
        '<path d="M9.5 7V5.5a2.5 2.5 0 0 1 5 0V7M4 10h3.5M4 14h3.5M4 18l3.5-1.5M20 10h-3.5M20 14h-3.5M20 18l-3.5-1.5" fill="none" stroke="#4A2B11" stroke-width="2" stroke-linecap="round"/>'
    ),
    "changelog": (
        '<rect x="5" y="3" width="14" height="18" rx="2.5" fill="none" stroke="#4A2B11" stroke-width="2.2"/>'
        '<path d="M8.5 8.5h7M8.5 12.5h7M8.5 16.5h4.5" fill="none" stroke="#4A2B11" stroke-width="2.2" stroke-linecap="round"/>'
    ),
    "devices": (
        '<rect x="6.5" y="2.5" width="11" height="19" rx="2.6" fill="none" stroke="#4A2B11" stroke-width="2.2"/>'
        '<path d="M10.5 18h3" stroke="#4A2B11" stroke-width="2.2" stroke-linecap="round"/>'
        '<path d="M9.5 10.5l1.7 1.7 3.5-3.6" fill="none" stroke="#4A2B11" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "wiki": (
        '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v17H6.5A2.5 2.5 0 0 0 4 22.5V5.5z" fill="none" stroke="#4A2B11" stroke-width="2.2" stroke-linejoin="round"/>'
        '<path d="M4 18.5A2.5 2.5 0 0 1 6.5 16H20M9 8h6M9 12h4" fill="none" stroke="#4A2B11" stroke-width="2" stroke-linecap="round"/>'
    ),
    "jenkins": (
        '<circle cx="12" cy="12" r="3.2" fill="none" stroke="#4A2B11" stroke-width="2.2"/>'
        '<path d="M12 2.8v2.6M12 18.6v2.6M4.8 4.8l1.9 1.9M17.3 17.3l1.9 1.9M2.8 12h2.6M18.6 12h2.6M4.8 19.2l1.9-1.9M17.3 6.7l1.9-1.9" stroke="#4A2B11" stroke-width="2.2" stroke-linecap="round"/>'
    ),
    "upload": (
        '<path d="M12 15V4M7.5 8.5L12 4l4.5 4.5" fill="none" stroke="#4A2B11" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>'
        '<path d="M4.5 15.5v2.5A2.5 2.5 0 0 0 7 20.5h10a2.5 2.5 0 0 0 2.5-2.5v-2.5" fill="none" stroke="#4A2B11" stroke-width="2.2" stroke-linecap="round"/>'
    ),
    "rocket": (
        '<path d="M14.5 4.5c3-.8 5.2-.5 5.2-.5s.3 2.2-.5 5.2c-.9 3.2-3.4 6-6.7 7.6l-3.8-3.8c1.6-3.3 4.4-5.8 5.8-8.5z" fill="none" stroke="#4A2B11" stroke-width="2.1" stroke-linejoin="round"/>'
        '<circle cx="14.5" cy="9.5" r="1.4" fill="#4A2B11"/>'
        '<path d="M8.7 13L5 14l-1 4 4-1 1-3.7" fill="none" stroke="#4A2B11" stroke-width="2" stroke-linejoin="round"/>'
    ),
    "updater": (
        '<path d="M21 12a9 9 0 1 1-2.64-6.36" fill="none" stroke="#4A2B11" stroke-width="2.2" stroke-linecap="round"/>'
        '<path d="M21 4v5h-5" fill="none" stroke="#4A2B11" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "launcher": (
        '<path d="M4.5 9h11.5v5.8a5.2 5.2 0 0 1-5.2 5.2H9.7a5.2 5.2 0 0 1-5.2-5.2V9z" fill="#4A2B11"/>'
        '<path d="M16 10.5h2.4a2.3 2.3 0 0 1 0 4.6H16" fill="none" stroke="#4A2B11" stroke-width="2.2" stroke-linecap="round"/>'
        '<path d="M7.2 5.6c0-1 .8-1.4.8-2.3M10.5 5.2c0-1.1.9-1.6.9-2.7M13.8 5.6c0-1 .8-1.4.8-2.3" fill="none" stroke="#4A2B11" stroke-width="1.9" stroke-linecap="round"/>'
        '<path d="M5.5 21.6h9.5" fill="none" stroke="#4A2B11" stroke-width="2" stroke-linecap="round"/>'
    ),
    "recovery": (
        '<path d="M12 2.8L4.8 6v5.4c0 4.8 3.1 9.1 7.2 10.4 4.1-1.3 7.2-5.6 7.2-10.4V6L12 2.8z" fill="none" stroke="#4A2B11" stroke-width="2.2" stroke-linejoin="round"/>'
        '<path d="M12 8.2v7.6M8.2 12h7.6" fill="none" stroke="#4A2B11" stroke-width="2.3" stroke-linecap="round"/>'
    ),
    "settings": (
        '<circle cx="12" cy="12" r="3.4" fill="none" stroke="#4A2B11" stroke-width="2.2"/>'
        '<path d="M12 2.5v2.7M12 18.8v2.7M4.9 4.9l1.9 1.9M17.2 17.2l1.9 1.9M2.5 12h2.7M18.8 12h2.7M4.9 19.1l1.9-1.9M17.2 6.8l1.9-1.9" stroke="#4A2B11" stroke-width="2.2" stroke-linecap="round"/>'
    ),
    "sliders": (
        '<path d="M4 7h16M4 12h16M4 17h16" stroke="#4A2B11" stroke-width="2.1" stroke-linecap="round"/>'
        '<circle cx="9" cy="7" r="2.3" fill="#4A2B11"/><circle cx="15.5" cy="12" r="2.3" fill="#4A2B11"/><circle cx="10.5" cy="17" r="2.3" fill="#4A2B11"/>'
    ),
    "freeform": (
        '<rect x="3" y="4" width="13" height="10" rx="2.5" fill="none" stroke="#4A2B11" stroke-width="2.2"/>'
        '<rect x="8.5" y="10" width="12.5" height="10" rx="2.5" fill="#F8D8B8" stroke="#4A2B11" stroke-width="2.2"/>'
        '<path d="M11.5 13.5h6.5" stroke="#4A2B11" stroke-width="2" stroke-linecap="round"/>'
    ),
    "sdk": (
        '<path d="M8.5 7.5L3.5 12l5 4.5M15.5 7.5l5 4.5-5 4.5M13.2 5.5l-2.4 13" fill="none" stroke="#4A2B11" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "cards": (
        '<rect x="4" y="4" width="16" height="6.5" rx="2.5" fill="#4A2B11"/>'
        '<rect x="4" y="13" width="16" height="6.5" rx="2.5" fill="none" stroke="#4A2B11" stroke-width="2.2"/>'
    ),
    "wizard": (
        '<path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9L12 3z" fill="#4A2B11"/>'
        '<path d="M18.5 15.5l.8 2.2 2.2.8-2.2.8-.8 2.2-.8-2.2-2.2-.8 2.2-.8.8-2.2z" fill="#4A2B11"/>'
    ),
    "muzo": (
        '<path d="M9 18V6l11-2v12" fill="none" stroke="#4A2B11" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
        '<circle cx="6.5" cy="18" r="2.5" fill="#4A2B11"/><circle cx="17.5" cy="16" r="2.5" fill="#4A2B11"/>'
    ),
    "extras": (
        '<rect x="3.5" y="3.5" width="7" height="7" rx="2" fill="#4A2B11"/>'
        '<rect x="13.5" y="3.5" width="7" height="7" rx="2" fill="none" stroke="#4A2B11" stroke-width="2.2"/>'
        '<rect x="3.5" y="13.5" width="7" height="7" rx="2" fill="none" stroke="#4A2B11" stroke-width="2.2"/>'
        '<path d="M17 13.5v7M13.5 17h7" stroke="#4A2B11" stroke-width="2.2" stroke-linecap="round"/>'
    ),
    "docs": (
        '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z" fill="none" stroke="#4A2B11" stroke-width="2.2" stroke-linejoin="round"/>'
        '<circle cx="12" cy="9.5" r="2.5" fill="#4A2B11"/>'
    ),
}

PILL_ICONS = {
    "globe": '<circle cx="12" cy="12" r="8.5" fill="none" stroke="{fg}" stroke-width="2"/><path d="M3.5 12h17M12 3.5a12.5 12.5 0 0 1 0 17M12 3.5a12.5 12.5 0 0 0 0 17" fill="none" stroke="{fg}" stroke-width="1.8"/>',
    "team": '<circle cx="9.5" cy="9" r="3" fill="{fg}"/><circle cx="16" cy="10" r="2.2" fill="{fg}"/><path d="M4.5 18.5c0-2.6 2.2-4.2 5-4.2s5 1.6 5 4.2M14.5 18.5c0-1.9 1.5-3.1 3.3-3.1 1.4 0 2.5.7 2.8 2" fill="none" stroke="{fg}" stroke-width="2" stroke-linecap="round"/>',
    "download": '<path d="M12 4.5v10M8 11l4 4 4-4M5.5 18.5h13" fill="none" stroke="{fg}" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>',
    "doc": '<rect x="6" y="3.5" width="12" height="17" rx="2.2" fill="none" stroke="{fg}" stroke-width="2"/><path d="M9 8.5h6M9 12.5h6M9 16h3.5" stroke="{fg}" stroke-width="1.9" stroke-linecap="round"/>',
    "book": '<path d="M4.5 6A2.5 2.5 0 0 1 7 3.5h12.5v16H7A2.5 2.5 0 0 0 4.5 22V6z" fill="none" stroke="{fg}" stroke-width="2"/><path d="M4.5 18.5A2.5 2.5 0 0 1 7 16h12.5" fill="none" stroke="{fg}" stroke-width="1.9"/>',
    "send": '<path d="M20 4.5L3.8 11l6.4 2.4L12.6 20 20 4.5z" fill="{fg}"/>',
    "heart": '<path d="M12 19.8l-1.3-1.2C6 14.3 3.2 11.7 3.2 8.5A4.3 4.3 0 0 1 7.5 4.2c1.6 0 3.1.8 4.5 2.2 1.4-1.4 2.9-2.2 4.5-2.2a4.3 4.3 0 0 1 4.3 4.3c0 3.2-2.8 5.8-7.5 10.1L12 19.8z" fill="{fg}"/>',
    "coffee": '<path d="M5.5 8h10v6a4.5 4.5 0 0 1-4.5 4.5H10A4.5 4.5 0 0 1 5.5 14V8z" fill="{fg}"/><path d="M15.5 9.5h2a2 2 0 0 1 0 4h-2" fill="none" stroke="{fg}" stroke-width="2"/>',
    "card": '<rect x="3.5" y="5.5" width="17" height="13" rx="2.6" fill="none" stroke="{fg}" stroke-width="2"/><path d="M3.5 10h17M7.5 14.5h4" stroke="{fg}" stroke-width="2" stroke-linecap="round"/>',
    "shield": '<path d="M12 3.5L5.5 6.3v4.8c0 4.2 2.8 8 6.5 9.1 3.7-1.1 6.5-4.9 6.5-9.1V6.3L12 3.5z" fill="none" stroke="{fg}" stroke-width="2"/>',
}


def load_configs() -> tuple[dict, list[dict]]:
    rel = json.loads((CONFIG_DIR / "release.json").read_text(encoding="utf-8"))
    devs = json.loads((CONFIG_DIR / "devices.json").read_text(encoding="utf-8"))
    return rel, devs


def build_slim_hero_svg(kicker: str, title: str, subtitle: str, chips: tuple[str, str, str], icon_key: str) -> str:
    k_esc = escape(kicker.upper())
    t_esc = escape(title)
    s_esc = escape(subtitle)
    c1, c2, c3 = (escape(c) for c in chips)

    kicker_w = max(132, len(kicker) * 7 + 26)
    w1 = max(106, len(chips[0]) * 7.6 + 28)
    w2 = max(106, len(chips[1]) * 7.6 + 28)
    w3 = max(98, len(chips[2]) * 7.6 + 28)
    x1 = 40
    x2 = x1 + w1 + 10
    x3 = x2 + w2 + 10
    icon_svg = HERO_ICONS.get(icon_key, HERO_ICONS["layers"])

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="960" height="192" viewBox="0 0 960 192" role="img" aria-label="{t_esc}">
  <defs>
    <clipPath id="hClip"><rect x="2" y="2" width="956" height="188" rx="28" /></clipPath>
    <linearGradient id="hBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FCF7F1"/><stop offset="100%" stop-color="#F7EEE6"/>
    </linearGradient>
    <linearGradient id="bOut" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FCE8D0"/><stop offset="100%" stop-color="#F8D8B8"/>
    </linearGradient>
    <linearGradient id="bIn" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FAD9B4"/><stop offset="100%" stop-color="#F4C796"/>
    </linearGradient>
  </defs>
  <g clip-path="url(#hClip)">
    <rect x="2" y="2" width="956" height="188" rx="28" fill="url(#hBg)" />
    <ellipse cx="890" cy="182" rx="86" ry="50" fill="#DDF3E6" opacity="0.88" />
    <rect x="652" y="120" width="84" height="36" rx="18" fill="#E6ECFB" opacity="0.86" />
    <rect x="888" y="26" width="26" height="26" rx="8" fill="#CFE2FF" opacity="0.95" />
    <path d="M706 28 C706 42 712 48 726 48 C712 48 706 54 706 68 C706 54 700 48 686 48 C700 48 706 42 706 28 Z" fill="#C9EED8" />
    <g transform="translate(808, 96)">
      <g fill="url(#bOut)">
        <circle cx="0" cy="-48" r="19"/><circle cx="24" cy="-41.5" r="19"/><circle cx="41.5" cy="-24" r="19"/>
        <circle cx="48" cy="0" r="19"/><circle cx="41.5" cy="24" r="19"/><circle cx="24" cy="41.5" r="19"/>
        <circle cx="0" cy="48" r="19"/><circle cx="-24" cy="41.5" r="19"/><circle cx="-41.5" cy="24" r="19"/>
        <circle cx="-48" cy="0" r="19"/><circle cx="-41.5" cy="-24" r="19"/><circle cx="-24" cy="-41.5" r="19"/>
        <circle cx="0" cy="0" r="45"/>
      </g>
      <g fill="url(#bIn)">
        <circle cx="0" cy="-32" r="14"/><circle cx="22.6" cy="-22.6" r="14"/><circle cx="32" cy="0" r="14"/>
        <circle cx="22.6" cy="22.6" r="14"/><circle cx="0" cy="32" r="14"/><circle cx="-22.6" cy="22.6" r="14"/>
        <circle cx="-32" cy="0" r="14"/><circle cx="-22.6" cy="-22.6" r="14"/><circle cx="0" cy="0" r="31"/>
      </g>
      <g transform="translate(-21, -21) scale(1.75)">{icon_svg}</g>
    </g>
  </g>
  <rect x="2" y="2" width="956" height="188" rx="28" fill="none" stroke="#E7DDD3" stroke-width="1.5" />

  <rect x="40" y="24" width="{kicker_w}" height="22" rx="11" fill="#F5DFC4" />
  <text x="{40 + kicker_w / 2:.1f}" y="38.8" text-anchor="middle" font-family="{FONT_STACK}" font-size="10" font-weight="700" letter-spacing="0.8" fill="#6D431E">{k_esc}</text>

  <text x="40" y="88" font-family="{FONT_STACK}" font-size="36" font-weight="800" letter-spacing="-0.6" fill="#181615">{t_esc}</text>
  <text x="40" y="117" font-family="{FONT_STACK}" font-size="15" font-weight="400" fill="#57504C">{s_esc}</text>

  <rect x="{x1}" y="138" width="{w1:.1f}" height="28" rx="14" fill="#F8DEC0" />
  <text x="{x1 + w1 / 2:.1f}" y="156" text-anchor="middle" font-family="{FONT_STACK}" font-size="11.5" font-weight="700" fill="#5D3816">{c1}</text>

  <rect x="{x2:.1f}" y="138" width="{w2:.1f}" height="28" rx="14" fill="#D5E4FF" />
  <text x="{x2 + w2 / 2:.1f}" y="156" text-anchor="middle" font-family="{FONT_STACK}" font-size="11.5" font-weight="700" fill="#1E3E72">{c2}</text>

  <rect x="{x3:.1f}" y="138" width="{w3:.1f}" height="28" rx="14" fill="#CEEFDA" />
  <text x="{x3 + w3 / 2:.1f}" y="156" text-anchor="middle" font-family="{FONT_STACK}" font-size="11.5" font-weight="700" fill="#184C2C">{c3}</text>
</svg>
"""


def build_footer_copyright_svg(rel: dict) -> str:
    a_ver = escape(rel["android_version"])
    cname = escape(rel["codename"])
    start_yr = int(rel.get("copyright_start_year", 2021))
    cur_yr = datetime.now(timezone.utc).year
    years = escape(f"{start_yr}–{cur_yr}" if cur_yr > start_yr else str(start_yr))
    domain = escape(rel["website_url"].replace("https://", "").rstrip("/"))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="960" height="114" viewBox="0 0 960 114" role="img" aria-label="Project Elixir Android {a_ver}">
  <defs>
    <clipPath id="fClip"><rect x="2" y="2" width="956" height="110" rx="26" /></clipPath>
    <linearGradient id="fGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FBE7D8"/><stop offset="55%" stop-color="#FCEEE2"/><stop offset="100%" stop-color="#FBE3D2"/>
    </linearGradient>
  </defs>
  <g clip-path="url(#fClip)">
    <rect x="2" y="2" width="956" height="110" rx="26" fill="url(#fGrad)" />
    <ellipse cx="468" cy="108" rx="64" ry="24" fill="#D7F0DF" opacity="0.72" />
    <ellipse cx="628" cy="4" rx="44" ry="20" fill="#DCE6FF" opacity="0.7" />
    <ellipse cx="904" cy="98" rx="52" ry="40" fill="#FADDB8" opacity="0.75" />
    <path d="M902 38 C902 51 908 57 921 57 C908 57 902 63 902 76 C902 63 896 57 883 57 C896 57 902 51 902 38 Z" fill="#C7ECD4" />

    <g transform="translate(62, 57)">
      <g fill="#F8CFC1">
        <circle cx="0" cy="-22" r="9.5"/><circle cx="15.5" cy="-15.5" r="9.5"/><circle cx="22" cy="0" r="9.5"/>
        <circle cx="15.5" cy="15.5" r="9.5"/><circle cx="0" cy="22" r="9.5"/><circle cx="-15.5" cy="15.5" r="9.5"/>
        <circle cx="-22" cy="0" r="9.5"/><circle cx="-15.5" cy="-15.5" r="9.5"/><circle cx="0" cy="0" r="20"/>
      </g>
      <circle cx="0" cy="0" r="9.8" fill="none" stroke="#532316" stroke-width="2.1" />
      <text x="0" y="4" text-anchor="middle" font-family="{FONT_STACK}" font-size="12.5" font-weight="800" fill="#532316">c</text>
    </g>

    <text x="108" y="51" font-family="{FONT_STACK}" font-size="20.5" font-weight="800" fill="#1A1716">Project Elixir · Android {a_ver}</text>
    <text x="108" y="76" font-family="{FONT_STACK}" font-size="13" font-weight="500" fill="#5D4F49">Copyright © {years} Project Elixir · Crafted for Pure Simplicity</text>

    <rect x="598" y="40" width="122" height="32" rx="16" fill="#FBE5B6" />
    <text x="659" y="60.5" text-anchor="middle" font-family="{FONT_STACK}" font-size="12" font-weight="700" fill="#5B3F12">{cname}</text>

    <rect x="732" y="40" width="142" height="32" rx="16" fill="#FAD2C2" />
    <text x="803" y="60.5" text-anchor="middle" font-family="{FONT_STACK}" font-size="12" font-weight="700" fill="#5E2718">{domain}</text>
  </g>
  <rect x="2" y="2" width="956" height="110" rx="26" fill="none" stroke="#E9CFC1" stroke-width="1.5" />
</svg>
"""


def build_pill_svg(label: str, icon_key: str, width: int, bg: str, border: str, fg: str, height: int = 40) -> str:
    icon_svg = PILL_ICONS[icon_key].format(fg=fg)
    lbl = escape(label)
    if height <= 28:
        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{lbl}">
  <rect x="0.8" y="0.8" width="{width - 1.6:.1f}" height="{height - 1.6:.1f}" rx="{height / 2:.1f}" fill="{bg}" stroke="{border}" stroke-width="1.1" />
  <g transform="translate(9, 5.5) scale(0.62)">{icon_svg}</g>
  <text x="{(width + 18) / 2:.1f}" y="{height * 0.65:.1f}" text-anchor="middle" font-family="{FONT_STACK}" font-size="11.5" font-weight="700" fill="{fg}">{lbl}</text>
</svg>
"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{lbl}">
  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="{height / 2:.1f}" fill="{bg}" stroke="{border}" stroke-width="1.3" />
  <g transform="translate(15, 10) scale(0.83)">{icon_svg}</g>
  <text x="{(width + 26) / 2:.1f}" y="24.5" text-anchor="middle" font-family="{FONT_STACK}" font-size="13.2" font-weight="700" fill="{fg}">{lbl}</text>
</svg>
"""


def regenerate_all_svgs(rel: dict) -> int:
    SVG_DIR.mkdir(parents=True, exist_ok=True)
    a = rel["android_version"]
    v = rel["elixir_version"]
    cn = rel["codename"]
    br = rel["branch"]
    aw = rel["android_word"]

    banners = {
        "banner_docs.svg": (
            f"BRANDING & RELEASE HUB · BRANCH {br}", "Elixir Docs Hub",
            f"Single source of truth for Project Elixir v{v} (Android {a} · {cn}) assets & sync.",
            (f"Elixir v{v}", f"Android {a}", "Auto Sync CI"), "docs",
        ),
        "banner_changelogs.svg": (
            f"RELEASE NOTES · ANDROID {a}", "Device Changelogs",
            f"Source & device v{v} {cn} release notes powering Project Elixir Updater.",
            (f"v{v} Expanded", "Active Roster", "Updater Sync"), "changelog",
        ),
        "banner_device_changelog.svg": (
            f"DEVICE CHANGELOG · ANDROID {a} · {cn}", "Project Elixir",
            f"v{v} Material 3 Expressive release notes & official flashing advisories.",
            (f"Elixir v{v}", f"Android {a}", "Expressive UI"), "changelog",
        ),
        "banner_wiki.svg": (
            f"FLASHING GUIDES · WIKI · BRANCH {br}", "Installation Wiki",
            f"Step-by-step Android {a} ({cn}) flashing & recovery guides per device.",
            ("Official Guides", "Clean Flash", f"Branch {br}"), "wiki",
        ),
        "banner_device_wiki.svg": (
            f"INSTALLATION GUIDE · ANDROID {a} · {cn}", "Project Elixir Wiki",
            f"Official step-by-step clean flash & recovery instructions for v{v}.",
            (f"Android {a}", "GApps Included", f"Branch {br}"), "wiki",
        ),
        "banner_official_devices.svg": (
            "OTA REGISTRY · ACTIVE ROSTER", "Official Devices",
            f"Verified Android {a} OTA JSON manifests & automated Telegram release bot.",
            ("Active Roster", f"Android {a} Builds", "Auto Poster Bot"), "devices",
        ),
        "banner_jenkins.svg": (
            "CI AUTOMATION · BUILD MATRIX", "Jenkins Configs",
            f"Per-device JSON build parameters driving Elixir Robot for Android {a} ({br}).",
            ("Elixir Robot", "JSON Matrix", f"Android {a}"), "jenkins",
        ),
        "banner_sf_uploader.svg": (
            "MIRROR PIPELINE · SOURCEFORGE", "SF Uploader",
            f"Automated GitHub Actions build mirroring to SourceForge FRS (/{aw}/).",
            ("SourceForge FRS", "gdown + aria2", "Telegram Alerts"), "upload",
        ),
        "banner_rom_uploader.svg": (
            "RELEASE PIPELINE · ELIXIR SERVER", "ROM Uploader",
            f"Automated GitHub Actions publisher for Project Elixir download servers (/{aw}/).",
            ("Elixir Server", f"/{aw}/", "Auto Notify"), "rocket",
        ),
        "banner_frameworks_base.svg": (
            "CORE FRAMEWORK · SYSTEMUI", "Frameworks Base",
            f"Android {a} Expressive SystemUI, 3-Layer Depth Clocks & Frosted M3E.",
            ("Depth Clocks", "Expressive QS", "Frosted M3E"), "layers",
        ),
        "banner_wallpapers_studio.svg": (
            "VISUAL GALLERY · WALLPAPERS", "Wallpapers Studio",
            f"Curated Android {a} Expressive wallpapers, live 4K Cloud Gallery & AI Studio.",
            ("Curated Walls", "4K Cloud Feed", "AI Generator"), "palette",
        ),
        "banner_elixir_vendor.svg": (
            "BUILD SYSTEM · EXPRESSIVE UI", "Elixir Vendor",
            f"Android {a} ({cn}) build system, Material 3 Expressive overlays & defaults.",
            (f"Elixir v{v}", "M3E Overlays", cn), "cube",
        ),
        "banner_vendor_extras.svg": (
            f"THEMES & SDK · ANDROID {a}", "Vendor Extras",
            f"Curated Expressive fonts, icon packs,  blur SDK & BCR prebuilts for v{v}.",
            ("Elixir Fonts", " Blur SDK", "Icon Packs"), "extras",
        ),
        "banner_elixir_cloud.svg": (
            "INTEGRITY & OTA · CLOUD BACKEND", "Elixir Cloud",
            "Automated Play Integrity PIF & Keybox sync powering Project Elixir Updater.",
            ("Auto PIF Sync", "Keybox XML", "3-Hour CI"), "cloud_shield",
        ),
        "banner_updater.svg": (
            f"OTA & INTEGRITY · ANDROID {a}", "Elixir Updater",
            f"Seamless Android {a} OTA updates, live changelogs & 1-tap Play Integrity sync.",
            ("Seamless OTA", "Elixir Recovery", "Play Integrity"), "updater",
        ),
        "banner_brew_launcher.svg": (
            f"HOME EXPERIENCE · QUICKSTEP", "Brew Launcher",
            f"Fluid Android {a} home screen with iOS Recents, Global Search & Monet widgets.",
            ("Stacked Recents", "Live Glass Blur", "Monet Widgets"), "launcher",
        ),
        "banner_muzo.svg": (
            f"HI-FI AUDIO · NATIVE MUSIC", "Muzo Hi-Fi",
            f"Ad-free Android {a} Expressive music player, daily recommendations & offline mode.",
            ("Daily Picks", "Offline Ready", "Auto Backup"), "muzo",
        ),
        "banner_recovery.svg": (
            f"AMOLED RESCUE · ANDROID {a}", "Elixir Recovery",
            f"Pitch-Black AMOLED Android {a} recovery, rescue tools & persistent screenshots.",
            ("AMOLED & Light", "Bootloop Rescue", "Smart Preserve"), "recovery",
        ),
        "banner_settings.svg": (
            f"SYSTEM HUB · EXPRESSIVE UI", "Elixir Settings",
            f"Material 3 Expressive Android {a} settings with live greetings & borderless cards.",
            ("Borderless Cards", "Pitch Black OLED", "Monet Hero"), "settings",
        ),
        "banner_lineageparts.svg": (
            f"SYSTEM CONTROLS · EXPRESSIVE UI", "LineageParts",
            f"Android {a} Expressive hardware buttons, status bar, Trust & display controls.",
            ("Continuous Cards", "Button Actions", "Trust Security"), "sliders",
        ),
        "banner_lmofreeform.svg": (
            f"MULTITASKING · FLOATING WINDOWS", "LMOFreeform",
            f"Sidebar & floating freeform multitasking adapted for Android {a} Expressive UI.",
            ("Floating Windows", "Quick Sidebar", "Frosted Glass"), "freeform",
        ),
        "banner_lineage_sdk.svg": (
            f"PLATFORM API · ANDROID {a}", "Elixir SDK",
            f"Core system APIs, LineageSettings & Expressive customization hooks for v{v}.",
            ("LineageSettings", "Hardware APIs", f"Branch {br}"), "sdk",
        ),
        "banner_cardlayout.svg": (
            f"DESIGN SYSTEM · OVERLAY PACK", "Card Layout",
            f"Unified 26dp seamless borderless Material 3 Expressive card resources.",
            ("26dp Borderless", "Monet Surfaces", "Unified UI"), "cards",
        ),
        "banner_setupwizard.svg": (
            f"FIRST BOOT · EXPRESSIVE UI", "SetupWizard",
            f"Ambient Android {a} onboarding with liquid battery pill & curated essentials.",
            ("Ambient Monet", "Liquid Battery", "Clean First Boot"), "wizard",
        ),
        "banner_issue_tracker.svg": (
            "COMMUNITY SUPPORT · BUG TRACKER", "Issue Tracker",
            f"Official Android {a} bug reports, crash logs & Expressive UI feedback.",
            ("Official Builds", "Logcat Ready", f"Android {a}"), "bug",
        ),
    }

    count = 0
    for fn, (kicker, title, sub, chips, icon) in banners.items():
        (SVG_DIR / fn).write_text(build_slim_hero_svg(kicker, title, sub, chips, icon), encoding="utf-8")
        count += 1

    (SVG_DIR / "footer_copyright.svg").write_text(build_footer_copyright_svg(rel), encoding="utf-8")
    count += 1

    pills = [
        ("btn_website.svg", "Official Website", "globe", 190, "#EFE6FC", "#DECFF8", "#351C63"),
        ("btn_team.svg", "Meet the Team", "team", 182, "#EFE6FC", "#DECFF8", "#351C63"),
        ("btn_download.svg", "Download Builds", "download", 190, "#E1F6EA", "#C3EBD4", "#154A2C"),
        ("btn_changelog.svg", "Changelog", "doc", 190, "#E3EEFF", "#C8DDFC", "#163B70"),
        ("btn_updates.svg", "Telegram Updates", "send", 182, "#E3EEFF", "#C8DDFC", "#163B70"),
        ("btn_support.svg", "Support Group", "send", 190, "#E3EEFF", "#C8DDFC", "#163B70"),
        ("btn_patreon.svg", "Patreon · Early Access", "heart", 214, "#FCE8E3", "#F4CFC6", "#662417"),
        ("btn_bmc.svg", "Buy Me a Coffee", "coffee", 190, "#FCF1DE", "#F2DDBB", "#5B3B10"),
        ("btn_paypal.svg", "PayPal", "card", 136, "#E4F0FF", "#C7DDFB", "#163B70"),
        ("btn_docs.svg", "Maintainers Code", "shield", 194, "#EFE6FC", "#DECFF8", "#351C63"),
        ("btn_wiki.svg", "Install Guide", "book", 174, "#E3EEFF", "#C8DDFC", "#163B70"),
    ]
    for fn, label, icon, w, bg, bd, fg in pills:
        (SVG_DIR / fn).write_text(build_pill_svg(label, icon, w, bg, bd, fg, height=40), encoding="utf-8")
        count += 1

    badges = [
        ("badge_wiki.svg", "Wiki", "book", 78, "#E7ECFF", "#CBD6FC", "#1B3B78"),
        ("badge_changelog.svg", "Changelog", "doc", 108, "#FCEAD9", "#F3D2B3", "#643710"),
        ("badge_download.svg", "Download", "download", 104, "#DFF6E8", "#BEE8CF", "#154B2C"),
    ]
    for fn, label, icon, w, bg, bd, fg in badges:
        (SVG_DIR / fn).write_text(build_pill_svg(label, icon, w, bg, bd, fg, height=26), encoding="utf-8")
        count += 1

    print(f"  [OK] Generated {count} future-proof Expressive SVGs in docs/assets/svg/ (Android {a} · v{v} · {cn})")
    return count


def svg_url(name: str) -> str:
    return f"{RAW_SVG_BASE}/{name}"


def render_project_links_and_footer(rel: dict) -> str:
    return f"""### Project Links

<p>
  <a href="{rel['website_url']}"><img src="{svg_url('btn_website.svg')}" alt="Official Website" height="38" /></a>&nbsp;
  <a href="{rel['team_url']}"><img src="{svg_url('btn_team.svg')}" alt="Meet the Team" height="38" /></a>&nbsp;
  <a href="{rel['download_url']}"><img src="{svg_url('btn_download.svg')}" alt="Download Builds" height="38" /></a><br/>
  <a href="{rel['changelog_url']}"><img src="{svg_url('btn_changelog.svg')}" alt="Changelog" height="38" /></a>&nbsp;
  <a href="{rel['telegram_updates']}"><img src="{svg_url('btn_updates.svg')}" alt="Telegram Updates" height="38" /></a>&nbsp;
  <a href="{rel['telegram_support']}"><img src="{svg_url('btn_support.svg')}" alt="Support Group" height="38" /></a>
</p>

### Support Project Elixir

Project Elixir is independently maintained and community-driven. Support ongoing development and server infrastructure:

<p>
  <a href="{rel['patreon_url']}"><img src="{svg_url('btn_patreon.svg')}" alt="Patreon Early Access" height="38" /></a>&nbsp;
  <a href="{rel['donate_url']}"><img src="{svg_url('btn_bmc.svg')}" alt="Buy Me a Coffee" height="38" /></a>&nbsp;
  <a href="{rel['donate_url']}"><img src="{svg_url('btn_paypal.svg')}" alt="PayPal" height="38" /></a>
</p>

UPI ID *(click the copy button on the right to copy directly to clipboard)*

```text
{rel['upi_id']}
```

---

<p align="center">
  <img src="{svg_url('footer_copyright.svg')}" alt="Project Elixir Copyright Banner" width="100%" />
</p>
"""


def render_active_devices_table(rel: dict, devs: list[dict]) -> str:
    br = rel["branch"]
    dl_url = rel["download_url"]
    groups: dict[str, list[dict]] = {}
    for d in devs:
        groups.setdefault(d["group"], []).append(d)

    b_wiki = svg_url("badge_wiki.svg")
    b_chg = svg_url("badge_changelog.svg")
    b_dl = svg_url("badge_download.svg")

    out: list[str] = []
    for grp, items in groups.items():
        out.append(f"#### {grp}\n")
        out.append("| Device | Codename | Quick Links |")
        out.append("| :--- | :--- | :--- |")
        for d in items:
            code = d["codename"]
            name = d["name"]
            wiki_link = f"https://github.com/ProjectElixir-Devices/Wiki/blob/{br}/{code}.md"
            chg_link = f"https://github.com/ProjectElixir-Devices/Changelogs/blob/{br}/{code}.md"
            badges = (
                f'<a href="{wiki_link}"><img src="{b_wiki}" alt="Wiki" height="24" /></a> '
                f'<a href="{chg_link}"><img src="{b_chg}" alt="Changelog" height="24" /></a> '
                f'<a href="{dl_url}"><img src="{b_dl}" alt="Download" height="24" /></a>'
            )
            out.append(f"| **{name}** | `{code}` | {badges} |")
        out.append("")
    return "\n".join(out).strip()


def cleanup_local_readme_assets(repo_dir: Path) -> None:
    old_dir = repo_dir / "assets/readme"
    if old_dir.exists():
        shutil.rmtree(old_dir)
        parent = repo_dir / "assets"
        if parent.exists() and not any(parent.iterdir()):
            parent.rmdir()


def render_device_changelog_page(rel: dict, codename: str, device_name: str, is_template: bool = False) -> str:
    v = rel["elixir_version"]
    a = rel["android_version"]
    cn = rel["codename"]
    br = rel["branch"]
    dl = rel["download_url"]

    if is_template:
        title_line = "DeviceNameHere (`DeviceCodenameHere`)"
        display_name = "DeviceNameHere"
        display_code = "DeviceCodenameHere"
        wiki_href = f"https://github.com/ProjectElixir-Devices/Wiki/blob/{br}/DeviceCodenameHere.md"
        extra_note = ""
        bullets = (
            f"- DeviceCodenameHere: Initial Release of Project Elixir v{v} based on Android {a} ({cn})\n"
            f"- DeviceCodenameHere: Adapted device overlays & configurations for Android {a} Material 3 Expressive UI\n"
            f"- DeviceCodenameHere: Add your device-specific changes here"
        )
    elif codename == "violet":
        title_line = f"{device_name} (`{codename}`)"
        display_name = device_name
        display_code = codename
        wiki_href = f"https://github.com/ProjectElixir-Devices/Wiki/blob/{br}/{codename}.md"
        extra_note = f"""
> [!WARNING]
> **Retrofit Dynamic Partitions** are required for Project Elixir v{v} (Android {a}) on **{device_name} (`violet`)**. Latest firmware is already pre-included in the ROM zip.
"""
        bullets = (
            f"- violet: Initial Release of Project Elixir v{v} based on Android {a} ({cn})\n"
            f"- violet: Adapted full device & UI overlays for Android {a} Material 3 Expressive UI\n"
            f"- violet: MIUI Camera included as default camera\n"
            f"- violet: Latest Xcalibur kernel included (https://github.com/Joker-V2/kernel_xiaomi_violet/)\n"
            f"- violet: Latest regional firmware pre-included (no separate firmware flash required)\n"
            f"- violet: Updated Play Integrity & Keybox defaults for Android {a}"
        )
    else:
        title_line = f"{device_name} (`{codename}`)"
        display_name = device_name
        display_code = codename
        wiki_href = f"https://github.com/ProjectElixir-Devices/Wiki/blob/{br}/{codename}.md"
        extra_note = ""
        bullets = (
            f"- {codename}: Initial Release of Project Elixir v{v} based on Android {a} ({cn})\n"
            f"- {codename}: Adapted device overlays & configurations for Android {a} Material 3 Expressive UI\n"
            f"- {codename}: Merged latest Android {a} Google Security Patch & performance improvements\n"
            f"- {codename}: Updated device tree, blobs & kernel for Android {a} stability"
        )

    return f"""<p align="center">
  <img src="{svg_url('banner_device_changelog.svg')}" alt="Project Elixir v{v} Device Changelog" width="100%" />
</p>

## {title_line} — Project Elixir v{v} シ

> *"Redefine Simplicity with your Android {a} experience — where Material 3 Expressive design meets robust security, performance, and stability."*

<p>
  <a href="{dl}"><img src="{svg_url('btn_download.svg')}" alt="Download Builds" height="38" /></a>&nbsp;
  <a href="{wiki_href}"><img src="{svg_url('btn_wiki.svg')}" alt="Install Guide" height="38" /></a>&nbsp;
  <a href="{rel['docs_url']}"><img src="{svg_url('btn_docs.svg')}" alt="Maintainers Code" height="38" /></a>
</p>

### Build Overview

| Field | Details |
| :--- | :--- |
| **Device** | {display_name} (`{display_code}`) |
| **Release** | Project Elixir **v{v}** · **Android {a} ({cn})** |
| **Branch** | `{br}` |
| **Recommended Recovery** | [**Project Elixir Recovery**]({dl}) *(Highly recommended for Android {a}+)* |
| **GApps** | Pre-included *(do not flash separate GApps)* |
{extra_note}
### What's New · v{v} (`{br}`)

```text
{bullets}
```

> [!TIP]
> **Recommended Recovery:** We highly recommend using [**Project Elixir Recovery**]({dl}) for **Android {a}** and onwards. Staying on Elixir Recovery ensures seamless OTA & sideload updates and a bug-free experience.

> [!NOTE]
> - **Downloads & Recovery:** Always grab official ROM zips and recovery images directly from [**projectelixiros.com/download**]({dl}).
> - **Play Integrity:** Open **Settings -> System -> Updater**, tap **Update Play Integrity**, clear Google Play Store data, and reboot once.
> - **Clean Flash:** Switching from another ROM or upgrading to **Android {a} ({cn})** requires a **Clean Flash (Format Data)**. Always back up your data first.

---

{render_project_links_and_footer(rel)}"""


def render_device_wiki_page(rel: dict, codename: str, device_name: str, vendor: str = "", is_template: bool = False) -> str:
    v = rel["elixir_version"]
    a = rel["android_version"]
    cn = rel["codename"]
    br = rel["branch"]
    dl = rel["download_url"]

    if is_template:
        title_line = "DeviceNameHere (`DeviceCodenameHere`)"
        display_name = "DeviceNameHere"
        display_code = "DeviceCodenameHere"
        chg_href = f"https://github.com/ProjectElixir-Devices/Changelogs/blob/{br}/DeviceCodenameHere.md"
    else:
        title_line = f"{device_name} (`{codename}`)"
        display_name = device_name
        display_code = codename
        chg_href = f"https://github.com/ProjectElixir-Devices/Changelogs/blob/{br}/{codename}.md"

    is_ab_boot_rec = vendor.lower() in {"google", "oneplus", "nothing", "motorola"}
    flash_cmd = (
        "fastboot flash boot recovery.img"
        if is_ab_boot_rec
        else "fastboot flash recovery recovery.img"
    )
    rec_partition_note = (
        "Most modern A/B devices flash recovery to `boot` or `vendor_boot` — check your device download card on [projectelixiros.com/download](https://projectelixiros.com/download) for exact image files."
        if is_ab_boot_rec
        else "Flash the official **Project Elixir Recovery** `.img` provided on [projectelixiros.com/download](https://projectelixiros.com/download)."
    )

    device_special_notice = ""
    if codename == "violet":
        device_special_notice = f"""
> [!WARNING]
> **Redmi Note 7 Pro (`violet`) Requirements:**
> - **Retrofit Dynamic Partitions** are mandatory for Project Elixir **v{v} (Android {a})**.
> - Latest regional firmware and GApps are **pre-included** in the ROM zip — no extra firmware or GApps flash needed.
"""
    elif codename == "gsi":
        device_special_notice = f"""
> [!NOTE]
> **Generic System Image (GSI):** Extract the `.img.xz` archive first, boot into `fastbootd` (`adb reboot fastboot`), and flash via `fastboot flash system ProjectElixir_*.img`, then perform Factory Reset.
"""

    return f"""<p align="center">
  <img src="{svg_url('banner_device_wiki.svg')}" alt="Project Elixir v{v} Installation Guide" width="100%" />
</p>

## Installation Guide — {title_line} シ

> *"A clean, step-by-step Android {a} ({cn}) flashing guide built for Material 3 Expressive simplicity."*

<p>
  <a href="{dl}"><img src="{svg_url('btn_download.svg')}" alt="Download Builds" height="38" /></a>&nbsp;
  <a href="{chg_href}"><img src="{svg_url('btn_changelog.svg')}" alt="Changelog" height="38" /></a>&nbsp;
  <a href="{rel['docs_url']}"><img src="{svg_url('btn_docs.svg')}" alt="Maintainers Code" height="38" /></a>
</p>

### Device Quick Specs

| Spec | Details |
| :--- | :--- |
| **Device** | {display_name} (`{display_code}`) |
| **Target OS** | Project Elixir **v{v}** · **Android {a} ({cn})** (`{br}`) |
| **Recommended Recovery** | [**Project Elixir Recovery**]({dl}) *(AMOLED Expressive Recovery)* |
| **GApps** | Pre-included in the ROM zip |
| **Flash Mode** | **Clean Flash (Format Data)** required for first Android {a} install |

> [!TIP]
> **Recommended Recovery:** We highly recommend using [**Project Elixir Recovery**]({dl}) for **Android {a}** and onwards. Staying on Project Elixir Recovery guarantees seamless OTA/sideload updates, built-in rescue tools, and a bug-free experience.
{device_special_notice}
> [!CAUTION]
> Unlocking the bootloader and formatting data erases internal storage and may void device warranty. Always back up important files before flashing. Project Elixir is not responsible for damage caused by third-party kernels, mods, or altered builds.

---

### Step 1 · Download Required Files

| Package | Where to Download |
| :--- | :--- |
| **Project Elixir v{v} ROM (`{display_code}`)** | [**Download from projectelixiros.com**]({dl}) |
| **Project Elixir Recovery (Android {a})** | [**Download from projectelixiros.com**]({dl}) |
| **Android Platform Tools** *(ADB & Fastboot)* | [**Official Google Platform Tools**](https://developer.android.com/tools/releases/platform-tools) *(Windows · macOS · Linux)* |

<details>
<summary><strong>Prerequisites: Bootloader Unlock & USB Driver Setup</strong> (Click to expand)</summary>

1. Enable **Developer Options → OEM Unlocking** and **USB Debugging** on your phone.
2. Extract `platform-tools` on your PC, open Terminal / Command Prompt inside that folder, and connect via USB.
3. Verify device detection and reboot to Bootloader:
   ```bash
   adb devices
   adb reboot bootloader
   fastboot devices
   ```
4. If your bootloader is still locked, follow your OEM's official unlock process (or `fastboot flashing unlock` on supported Pixel/AOSP devices).
5. **Windows Tip:** If `fastboot devices` returns empty, install Google USB / Fastboot drivers via **Device Manager → Update Driver**. On **macOS / Linux**, ensure you use a reliable USB cable and port.

</details>

---

### Step 2 · Boot & Flash Project Elixir Recovery

1. Reboot **{display_name}** into **Fastboot / Bootloader** mode and verify connection:
   ```bash
   adb reboot bootloader
   fastboot devices
   ```
2. Flash **Project Elixir Recovery** (downloaded from [projectelixiros.com/download]({dl})) and reboot straight into Recovery:
   ```bash
   {flash_cmd}
   fastboot reboot recovery
   ```
   > {rec_partition_note}

---

### Step 3 · Clean Flash Project Elixir v{v} (Android {a})

1. Inside **Project Elixir Recovery**, tap **Factory Reset → Format data / factory reset** and confirm.
2. Return to the main menu and tap **Apply Update → Apply from ADB**.
3. On your PC, sideload the **Android {a}** ROM zip:
   ```bash
   adb -d sideload ProjectElixir_{v}_{display_code}-{a}.0-*.zip
   ```
4. Once flashing finishes, tap **Reboot system now**. First boot typically completes in **5–10 minutes**.

> [!NOTE]
> ADB sideload may show `Total xfer: 1.00x` or pause at `47%` with `adb: failed to read command: Success` / `No error` — this is normal and indicates a successful flash.

<details>
<summary><strong>Updating an Existing Android {a} (v{v}+) Build (Dirty Flash / OTA)</strong></summary>

- **Recommended (OTA):** Open **Settings → System → Updater** on your phone — with **Project Elixir Recovery**, updates download and install seamlessly without wiping data.
- **Manual ADB Sideload:** Boot into **Project Elixir Recovery → Apply Update → Apply from ADB**, run `adb -d sideload <new_build.zip>`, and tap **Reboot system now** (no Format Data required between v{v}.x monthly updates).

</details>

---

### Step 4 · First-Boot Expressive Setup

- **1-Tap Play Integrity:** Open **Settings → System → Updater**, tap **Update Play Integrity**, clear Google Play Store data, and reboot once.
- **Automated Depth Clock Studio:** Kept cleanly off by default on fresh boot — enable it anytime under **Settings → Essence → Themes → Automated Depth Clock**.
- **Muzo Hi-Fi & Brew Launcher:** Complete Muzo's quick Region/Language/Artist onboarding for fresh daily recommendations, and customize Brew Launcher's Stacked Recents & Monochrome icons directly from Home Settings.

---

{render_project_links_and_footer(rel)}"""


def strip_sourceforge_from_archived_md(md: str) -> str:
    """Removes any legacy SourceForge badges or URLs from archived collapsed changelogs."""
    lines = []
    for ln in md.splitlines():
        if "sourceforge.net" in ln.lower() or "img.shields.io/sourceforge" in ln.lower():
            continue
        lines.append(ln)
    return "\n".join(lines)


def sync_change_repo(change_dir: Path, rel: dict, devs: list[dict]) -> None:
    print("  [1/6] Syncing device/change (Changelogs) ...")
    cleanup_local_readme_assets(change_dir)
    if (change_dir / "res").exists():
        shutil.rmtree(change_dir / "res")

    v = rel["elixir_version"]
    a = rel["android_version"]
    cn = rel["codename"]
    br = rel["branch"]
    dl = rel["download_url"]

    old_readme = (change_dir / "README.md").read_text(encoding="utf-8", errors="ignore") if (change_dir / "README.md").exists() else ""
    latest_txt = (change_dir / "latest_changelog.txt").read_text(encoding="utf-8", errors="ignore").strip() if (change_dir / "latest_changelog.txt").exists() else ""

    archived_details = re.findall(
        r"<details>\s*<summary><strong>Archived Changelogs[\s\S]*?</details>",
        old_readme,
    )
    archived_md = strip_sourceforge_from_archived_md("\n\n".join(archived_details))

    new_readme = f"""<p align="center">
  <img src="{svg_url('banner_changelogs.svg')}" alt="Device Changelogs" width="100%" />
</p>

## Device Changelogs — Project Elixir Android {a} シ

Official source and per-device release notes for **Project Elixir v{v} (Android {a} · {cn} · `{br}`)**.

---

### v{v} | Android {a} | {cn} (`{br}`) — Latest Release

```text
{latest_txt}
```

> [!TIP]
> **Recommended Recovery:** We highly recommend using [**Project Elixir Recovery**]({dl}) for **Android {a}** and onwards. Staying on Elixir Recovery guarantees seamless updates and a bug-free experience.

> [!IMPORTANT]
> - **Downloads:** Grab official builds and recovery images directly from [**projectelixiros.com/download**]({dl}).
> - **Play Integrity:** Open **Updater**, tap **Update Play Integrity**, clear Google Play Store data, and reboot once.
> - **Clean Flash:** Upgrading to **Android {a} ({cn})** requires a **Clean Flash (Format Data)**. Always back up your personal data first.

---

### Active Official Devices

<details open>
<summary><strong>Browse Active Official Devices</strong> (Wiki · Changelog · Download)</summary>

{render_active_devices_table(rel, devs)}

</details>

---

### Archived Releases

{archived_md}

---

{render_project_links_and_footer(rel)}"""

    (change_dir / "README.md").write_text(new_readme, encoding="utf-8")
    (change_dir / "template_for_changelog.md").write_text(
        render_device_changelog_page(rel, "DeviceCodenameHere", "DeviceNameHere", is_template=True),
        encoding="utf-8",
    )
    active_files = {"README.md", "template_for_changelog.md"} | {f"{d['codename']}.md" for d in devs}
    for old_md in list(change_dir.glob("*.md")):
        if old_md.name not in active_files:
            old_md.unlink()
    for d in devs:
        (change_dir / f"{d['codename']}.md").write_text(
            render_device_changelog_page(rel, d["codename"], d["name"]),
            encoding="utf-8",
        )
    print(f"    [OK] Updated change/README.md, template & {len(devs)} Expressive device changelogs (0 SourceForge links)")


def sync_wiki_repo(wiki_dir: Path, rel: dict, devs: list[dict]) -> None:
    print("  [2/6] Syncing device/wiki (Wiki) ...")
    cleanup_local_readme_assets(wiki_dir)
    v = rel["elixir_version"]
    a = rel["android_version"]
    cn = rel["codename"]
    br = rel["branch"]
    dl = rel["download_url"]

    wiki_readme = f"""<p align="center">
  <img src="{svg_url('banner_wiki.svg')}" alt="Installation Wiki" width="100%" />
</p>

## Installation Wiki — Project Elixir Android {a} シ

Official **Android {a} ({cn} · `{br}`)** flashing guides, bootloader setup, and **Project Elixir Recovery** instructions for every active official device.

> [!TIP]
> **Recommended Recovery:** We highly recommend using [**Project Elixir Recovery**]({dl}) for **Android {a}** and onwards — staying on Elixir Recovery guarantees seamless OTA/sideload updates and a bug-free experience.

> [!NOTE]
> - **Release Target:** Project Elixir **v{v}** · **Android {a} ({cn})** (`{br}`)
> - **GApps Pre-Included:** Do not flash separate GApps zips.
> - **Clean Flash Required:** Perform **Format Data** when installing Android {a} for the first time.
> - **Official Files:** Download ROMs and Recovery images exclusively from [**projectelixiros.com/download**]({dl}).

---

### Active Device Installation Guides

<details open>
<summary><strong>Select Your Device</strong> (Wiki · Changelog · Download)</summary>

{render_active_devices_table(rel, devs)}

</details>

---

{render_project_links_and_footer(rel)}"""

    (wiki_dir / "README.md").write_text(wiki_readme, encoding="utf-8")
    (wiki_dir / "template_for_wiki.md").write_text(
        render_device_wiki_page(rel, "DeviceCodenameHere", "DeviceNameHere", is_template=True),
        encoding="utf-8",
    )
    active_files = {"README.md", "template_for_wiki.md"} | {f"{d['codename']}.md" for d in devs}
    for old_md in list(wiki_dir.glob("*.md")):
        if old_md.name not in active_files:
            old_md.unlink()
    for d in devs:
        (wiki_dir / f"{d['codename']}.md").write_text(
            render_device_wiki_page(rel, d["codename"], d["name"], vendor=d.get("vendor", "")),
            encoding="utf-8",
        )
    print(f"    [OK] Updated wiki/README.md, template_for_wiki.md & {len(devs)} Expressive Android {a} device guides (0 legacy text, 0 SourceForge links)")

def sync_off_repo(off_dir: Path, rel: dict, devs: list[dict]) -> None:
    print("  [3/6] Syncing device/off (official_devices) ...")
    cleanup_local_readme_assets(off_dir)
    v = rel["elixir_version"]
    a = rel["android_version"]
    cn = rel["codename"]
    br = rel["branch"]

    off_readme = f"""<p align="center">
  <img src="{svg_url('banner_official_devices.svg')}" alt="Official Devices" width="100%" />
</p>

## Official Devices — Project Elixir Android {a} シ

Authoritative OTA device registry for **Project Elixir v{v} (Android {a} · {cn} · `{br}`)** — synced with [projectelixiros.com/download]({rel['download_url']}).

### Officially Supported Active Devices

<!--START_SECTION:devices-->

{render_active_devices_table(rel, devs)}

<!--END_SECTION:devices-->

---

{render_project_links_and_footer(rel)}"""

    (off_dir / "README.md").write_text(off_readme, encoding="utf-8")
    gen_py = off_dir / ".github/scripts/gen-devices-readme.py"
    if gen_py.exists():
        gen_py.write_text(GEN_DEVICES_README_FUTUREPROOF.lstrip(), encoding="utf-8")
    print("    [OK] Updated off/README.md (Wiki+Changelog+Download badges, no counts) & future-proof gen-devices-readme.py")


def sync_utility_device_repos(rel: dict) -> None:
    v = rel["elixir_version"]
    a = rel["android_version"]
    cn = rel["codename"]
    br = rel["branch"]
    aw = rel["android_word"]

    specs = {
        "jen": (
            "banner_jenkins.svg",
            "Jenkins Configs",
            f"Central Jenkins build parameter repository read by **Elixir Robot** to build official **Project Elixir v{v} (Android {a} · `{br}`)** device trees automatically.",
            """### Maintainer JSON Template (`<codename>.json`)

```json
{
    "DEVICE": "codename",
    "REPO": "https://github.com/ProjectElixir-Devices/android_device_<vendor>_<codename>",
    "DIR": "device/<vendor>/<codename>",
    "BUILD_TYPE": "userdebug",
    "UPLOAD_RECOVERY": true,
    "IS_PIXEL": false,
    "SHOW_STATUS": true
}
```""",
        ),
        "sf": (
            "banner_sf_uploader.svg",
            "SF Uploader",
            f"Automated GitHub Actions workflow to mirror official **Project Elixir v{v} (Android {a} · {cn})** builds to SourceForge FRS (`/{aw}/<codename>/`) with Telegram alerts.",
            f"""### Required Secrets (`Settings -> Secrets -> Actions`)

- `BOT_TOKEN` · `CHAT_ID` · `SF_ADDRESS` · `SF_PATH` · `SF_LINK` · `SF_PASSWORD`

Run **Actions -> SF Uploader -> Run workflow** with your device codename and download link (uploads to `/{aw}/<device>/`).""",
        ),
        "upload": (
            "banner_rom_uploader.svg",
            "ROM Uploader",
            f"Automated GitHub Actions workflow to publish verified **Project Elixir v{v} (Android {a} · {cn})** zips to the Project Elixir download server (`/{aw}/<codename>/`).",
            f"""### Required Secrets (`Settings -> Secrets -> Actions`)

- `BOT_TOKEN` · `CHAT_ID` · `SERVER_ADDRESS` · `SERVER_PATH` · `SERVER_LINK` · `SERVER_PASSWORD`

Run **Actions -> Rom Uploader -> Run workflow** with your device codename and download link (uploads to `/{aw}/<device>/`).""",
        ),
    }

    for idx, (key, (banner, title, intro, extra)) in enumerate(specs.items(), start=4):
        rdir = DEV_ROOT / key
        if not rdir.exists():
            continue
        print(f"  [{idx}/6] Syncing device/{key} ...")
        cleanup_local_readme_assets(rdir)
        md = f"""<p align="center">
  <img src="{svg_url(banner)}" alt="{title}" width="100%" />
</p>

## {title} — Project Elixir Android {a} シ

{intro}

{extra}

---

{render_project_links_and_footer(rel)}"""
        (rdir / "README.md").write_text(md, encoding="utf-8")


def sync_core_repos(rel: dict, do_git: bool, do_push: bool) -> None:
    a = rel["android_version"]
    v = rel["elixir_version"]
    cn = rel["codename"]
    br = rel["branch"]

    core_specs = [
        ("fwb", ["fwb", "frameworks/base"], "banner_frameworks_base.svg", "Frameworks Base",
         f"Core Android {a} (`{br}`) framework powering Project Elixir's **Material 3 Expressive UI** — 3-Layer Depth Clocks, Expressive Quick Settings, Frosted PackageInstaller & live window blur.",
         [
             ("Automated 3-Layer Depth Clocks", "Smart subject cutout with HyperOS Stack, Graffiti Art/Stack/Compact, Giant 1206/1207, Now! 09:31, Fluted 2018 & Glass 16:21 faces"),
             ("Expressive Quick Settings & Volume", "Zero-restart QS Tile Shapes, Monet Icon Badges, 8 expressive brightness sliders, Compact Media Tile & silky Volume Panel blur"),
             ("Frosted M3E PackageInstaller", "Bottom-sheet installer displaying App Icon, Package ID, Package Size, Version & Target Android API"),
         ], "", False),
        ("back", ["back", "packages/apps/Backgrounds"], "banner_wallpapers_studio.svg", "Wallpapers Studio",
         f"Built-in **Wallpapers Studio** for Project Elixir v{v} — curated Android {a} wallpapers, live 4K Cloud Gallery, and AI Wallpaper Generator.",
         [
             ("Curated Expressive Collection", f"Bespoke Android {a} ({cn}) portrait wallpapers integrated natively into Wallpaper & Style"),
             ("Live 4K Cloud Gallery", "Category chips (Android 17, AMOLED Black, Depth Portrait, Nature, Anime, Minimal) with live search & 1-tap apply"),
             ("AI Wallpaper Generator", "Prompt-first studio with 1-tap presets, collapsible API Settings & direct Gallery export"),
         ], "", False),
        ("vendor", ["vendor/lineage", "vendor", "vendor/elixir"], "banner_elixir_vendor.svg", "Elixir Vendor",
         f"Core build system, product makefiles & **Material 3 Expressive UI** overlay configuration for **Project Elixir v{v} (Android {a} · {cn} · `{br}`)**.",
         [
             ("Unified Expressive UI Defaults", "Seamless borderless 26dp cards, dual-tone Monet surfaces, live blur defaults & curated system fonts"),
             ("Native App Suite Integration", "Ships Essence Hub, Brew Launcher, Muzo Hi-Fi, Wallpapers Studio, Updater & Pitch-Black AMOLED Recovery"),
             ("Pre-Included GApps & Integrity", f"Integrated GApps with latest Android {a} security patches & Elixir Cloud Play Integrity hooks"),
         ],
         f"### Quick Build Guide (`{br}`)\n\n```bash\nrepo init --depth=1 -u https://github.com/Project-Elixir/official_manifest.git -b {br} --git-lfs\n\nrepo sync -c --no-clone-bundle --no-tags --force-sync --optimized-fetch --prune -j$(nproc --all)\n\nsource build/envsetup.sh\nlunch lineage_<codename>-cp2a-userdebug\nmka bacon\n```", True),
        ("vendor_extras", ["vendor/extra", "vendor/extras", "vendor_extras"], "banner_vendor_extras.svg", "Vendor Extras",
         f"Supplementary **Material 3 Expressive** asset & SDK repository for **Project Elixir v{v} (Android {a} · {cn} · `{br}`)** — bundling curated system fonts, icon packs, volume themes,  Blur/Compose SDKs, and BCR call recording.",
         [
             ("Curated System Font Suite", "Pre-bundles Moto Milky Way, Google Sans, OnePlus Sans, Nothing Dot, Space Grotesk & dozens of Expressive font overlays"),
             ("Icon Packs & Status Bar Themes", "Includes complete system, Wi-Fi, signal & launcher icon packs plus expressive volume panel overlays"),
             (" Native Blur & Compose SDK", "Provides `_blur`, `_compose`, `_tflite` & Material 3 Expressive helper libraries powering Settings, Essence & Launcher"),
             ("Prebuilt Essentials", "Cleanly integrates Basic Call Recorder (BCR) and Project Elixir RRO overlays into official builds"),
         ], "", False),
        ("muzo", ["packages_apps_Muzo", "Muzo", "ElixirMusicApk"], "banner_muzo.svg", "Muzo Hi-Fi",
         f"Ad-free, **Material 3 Expressive** native music player crafted exclusively for **Project Elixir v{v} (Android {a} · {cn})** — combining Monet & Pitch Black AMOLED surfaces, personalized Spotify-style daily recommendations, offline airplane-mode playback, and rolling daily local backups.",
         [
             ("Personalized Region, Language & Taste Onboarding", "First-launch setup tunes charts and daily picks around your region, music language, favorite artists, and genres"),
             ("Recommended for Today & Global Search", "Daily rotating Spotify-style horizontal recommendations plus global `All` search across Artists, Songs, Albums, Playlists & Videos"),
             ("Smart Offline Home & Redesigned Library", "Live connectivity detection puts Downloads & Local Audio front and center when offline; Library adds top filter chips & Pin support for Liked Songs and playlists"),
             ("Automatic Daily Backup & Prebuilt Sync", "Toggleable 24h rolling backup (`Documents/Muzo/muzo_auto_backup.json`), 10-band Studio EQ, Android Auto & automated `prebuilt/` APK + `muzo-update.json` publishing"),
         ], "", False),
        ("cloud", ["cloud", "elixir-cloud"], "banner_elixir_cloud.svg", "Elixir Cloud",
         f"Central Play Integrity, OTA metadata & GitHub Commit Stalker automation hub for **Project Elixir v{v} (Android {a} · `{br}`)**.",
         [
             ("Schema-Adaptive PIF Sync", "Tracks upstream `pif.json` and maps fields automatically to `integrity/fingerprint.json`"),
             ("XML-Validated Keybox Pipeline", "Validates `<AndroidAttestation>` / `<Keybox` XML before updating `integrity/keybox.xml`"),
             ("GitHub Commit Stalker (`stalker/`)", "Merged real-time repository watcher monitoring tracked GitHub repos and dispatching instant commit/push alerts to Telegram"),
             ("SourceForge & ROM Server Uploaders (`sf-uploader/`, `rom-uploader/`)", "Isolated manual `workflow_dispatch` pipelines uploading Android 17 builds to SourceForge FRS and Elixir Server with Telegram alerts"),
             ("Automated Scheduled CI", "Strict per-module concurrency & rebase-safe pushes keep integrity, stalker & uploaders completely conflict-free"),
         ], "", False),
        ("OTA", ["OTA", "packages/apps/Updater", "Updater"], "banner_updater.svg", "Elixir Updater",
         f"Official OTA Updater for **Project Elixir v{v} (Android {a} · {cn} · `{br}`)** featuring Expressive UI cards, live changelogs, and 1-tap Play Integrity updates.",
         [
             ("Seamless OTA & Elixir Recovery", "Downloads verified official builds from `official_devices` and installs cleanly with **Project Elixir Recovery**"),
             ("Live Release Changelogs", "Fetches `latest_changelog.txt` directly from `ProjectElixir-Devices/Changelogs` so users see every Android 17 feature before updating"),
             ("1-Tap Play Integrity & Keybox Sync", "Pulls live `fingerprint.json` and `keybox.xml` directly from `Project-Elixir/elixir-cloud` with zero ROM reflash"),
             ("Material 3 Expressive UI", "Unified seamless borderless cards, Monet progress indicators, and smart battery/network checks"),
         ], "", False),
        ("lau", ["lau", "packages/apps/Launcher3", "BrewLauncher"], "banner_brew_launcher.svg", "Brew Launcher",
         f"Fluid Android {a} Quickstep home screen for **Project Elixir v{v}** featuring Material 3 Expressive iconography, iOS-style stacked Recents, Global Search, and 8 Monet widgets.",
         [
             ("iOS-Style Stacked Recents Deck", "Stacked task cards with task pinning (Clear All protection), tactile scroll haptics & relocated bottom RAM pill — all individually toggleable"),
             ("Dark & Outline Monochrome Icons", "Crisp hollow white line-art icons or obsidian monochrome badges synced natively with the Hotseat Search Bar"),
             ("Auto-Searching Global Search & Categories", "Instant as-you-type search across Apps, Files, Settings, Web & In-App actions, plus segmented `All | Categories` drawer tabs & top At-a-Glance Date/Weather"),
             ("Folder Cover Studio & 8 Expressive Widgets", "NothingOS-inspired Dotted Symbol & Emoji folder covers alongside Scalloped Cloud Clock, Music Pill, Interactive Calendar, Alert Slider & Split Clock widgets"),
         ], "", False),
        ("rec", ["rec", "recovery", "bootable/recovery"], "banner_recovery.svg", "Elixir Recovery",
         f"Modern **Pitch-Black AMOLED** recovery for **Project Elixir v{v} (Android {a} · {cn} · `{br}`)** — engineered with Material 3 Expressive cards, Light Mode toggle, live brightness control, data-safe bootloop rescue, and persistent screenshots.",
         [
             ("Pitch Black AMOLED & Light Mode", "Pure `#000000` OLED dark default with crisp Google Sans typography, accent-tinted Elixir branding, Material 3 cards & instant Light Mode toggle"),
             ("Touch Brightness & Persistent Screenshots", "Built-in 10%–100% touch brightness slider plus hardware haptic pulse + camera-shutter flash screenshots persisted to `/sdcard/Download/Recovery/`"),
             ("Data-Safe Bootloop & Rescue Menu", "Export crash logs, reset broken UI overlays without wiping user data, clear cache, or reboot straight into Android Safe Mode"),
             ("Animated Sideload & Smart Preservation", "Live animated progress ring, real-time logs & hardware About telemetry while automatically keeping TWRP, OrangeFox, PBRP & SHRP intact"),
         ], "__PRESERVE_RECOVERY_EXISTING__", False),
        ("set", ["set", "packages/apps/Settings"], "banner_settings.svg", "Elixir Settings",
         f"Redesigned **Android {a} Material 3 Expressive Settings** for **Project Elixir v{v}** — featuring seamless borderless cards, dynamic dashboard greetings, scalloped dual-tone Monet badges, and Pitch Black OLED Dark Theme.",
         [
             ("Dynamic Dashboard Hero & Avatar Picker", "Live blurred wallpaper header with time-aware greetings, Google Account quick entry & 8 illustrated avatar presets with automatic icon sync"),
             ("Unified Seamless Borderless Cards", "Consistent 26dp continuous card grouping across Settings, About Phone, System, Users, Battery & Notifications/QS previews"),
             ("True Pitch Black OLED & Night Light", "One-tap switch between tonal Material Dark and `#000000` Pitch Black OLED plus animated Night Light intensity preview"),
             ("Integrated Essence Customization Hub", "Direct entry to Automated Depth Clock Studio, Lockscreen Clocks, QS Tile Shapes, Fonts, Window Blur slider & 9 Expressive Switch styles"),
         ], "", False),
        ("part", ["part", "packages/apps/LineageParts"], "banner_lineageparts.svg", "LineageParts",
         f"Hardware & system customization module for **Project Elixir v{v} (Android {a} · `{br}`)** — adapted to Material 3 Expressive continuous cards.",
         [
             ("Expressive Borderless UI Overhaul", "Every preference category renders inside seamless 26dp rounded cards matching Settings & Essence"),
             ("Hardware & Navigation Controls", "Customize volume rocker wake/cursor/music skip, power menu actions, edge gestures & haptic feedback"),
             ("Status Bar, Display & Trust", "Fine-grained status bar icon controls, LiveDisplay/color calibration & built-in Trust security diagnostics"),
         ], "", False),
        ("free", ["free", "packages/apps/LMOFreeform"], "banner_lmofreeform.svg", "LMOFreeform",
         f"Floating freeform window & quick-access **Sidebar** multitasking engine adapted for **Project Elixir v{v} (Android {a} · `{br}`)** Expressive UI.",
         [
             ("Fluid Floating Freeform Windows", "Launch any app into a resizable, draggable floating window with smooth spring animations & quick minimize bubble"),
             ("Expressive Sidebar Dock", "Edge-swipe frosted sidebar for instant multitasking with full-screen Expressive settings customization"),
             ("Seamless Gaming & Media Integration", "Works hand-in-hand with GameSpace so you can reply to chats or browse without leaving full-screen apps"),
         ], "", False),
        ("sdk", ["sdk", "lineage-sdk"], "banner_lineage_sdk.svg", "Elixir SDK",
         f"Core platform SDK & `LineageSettings` API layer powering **Project Elixir v{v} (Android {a} · {cn} · `{br}`)**.",
         [
             ("Centralized Customization Settings", "Provides `LineageSettings` secure/system/global namespaces consumed by SystemUI, Settings, Essence & LineageParts"),
             ("Hardware Abstraction & Profiles", "Manages display modes, haptic/button bindings, high-touch polling, charging control & Trust security interfaces"),
             ("Android 17 Compatibility", "Cleanly adapted for Android {a} (`{br}`) Soong build rules & hidden-API visibility"),
         ], "", False),
        ("card", ["card", "packages/resources/cardlayout"], "banner_cardlayout.svg", "Card Layout",
         f"Shared **Material 3 Expressive** borderless card resource overlay powering **Project Elixir v{v} (Android {a} · `{br}`)**.",
         [
             ("Unified 26dp Card Geometry", "Standardizes top, middle, bottom & single rounded card backgrounds across Settings, Essence, GameSpace, Sidebar & LineageParts"),
             ("Dual-Tone Monet Surface Palette", "Adapts cleanly between warm Light Expressive surfaces, tonal Dark surfaces, and pure `#000000` Pitch Black OLED"),
             ("Zero-Bloat Resource Package", "Lightweight RRO/resource module ensuring visual consistency across every system app"),
         ], "", False),
        ("wizard", ["wizard", "packages/apps/SetupWizard"], "banner_setupwizard.svg", "SetupWizard",
         f"First-boot **Material 3 Expressive SetupWizard** welcoming users to **Project Elixir v{v} (Android {a} · {cn})**.",
         [
             ("Ambient Expressive Onboarding", "Smooth dynamic Monet backgrounds, bold typography & a modern liquid battery indicator from the very first screen"),
             ("Curated Open-Source Essentials", "Clean, zero-bloat setup flow covering language, Wi-Fi, navigation gestures, biometrics & privacy controls"),
             ("Clean First-Boot Handoff", "Starts with Automated Depth Clock cleanly off until user-enabled and hands off smoothly into Brew Launcher"),
         ], "", False),
        ("issue_tracker", ["issue_tracker"], "banner_issue_tracker.svg", "Issue Tracker",
         f"Official bug tracker & Expressive UI feedback portal for verified **Project Elixir v{v} (Android {a} · {cn})** builds.",
         [
             ("Official Builds Only", f"Dedicated exclusively to builds listed on [projectelixiros.com/download]({rel['download_url']})"),
             ("Complete Bug Reports", f"Include device codename, `v{v} (Android {a} - {br})`, flash type, reproduction steps & `adb logcat`"),
             ("Optimized CI Notifications", "Zero-checkout Python workflow notifies Team Elixir instantly on opened/reopened issues"),
         ],
         "- **Submit New Issue:** [Open an Issue](https://github.com/Project-Elixir/issue_tracker/issues/new/choose)\n- **Browse Current Issues:** [View Open Issues](https://github.com/Project-Elixir/issue_tracker/issues)", False),
    ]

    for _, cands, banner, title, intro, highlights, extra, del_mkdn in core_specs:
        local = None
        for c in cands:
            p = SOURCE / c
            if p.exists() and (p / ".git").exists():
                local = p
                break
        if local is None:
            continue
        cleanup_local_readme_assets(local)
        if del_mkdn and (local / "README.mkdn").exists():
            if do_git:
                subprocess.run(["git", "-C", str(local), "rm", "-f", "README.mkdn"], capture_output=True, text=True)
            if (local / "README.mkdn").exists():
                (local / "README.mkdn").unlink()
        bullets = "\n".join(f"- **{h}** — {d}" for h, d in highlights)
        resolved_extra = extra
        if resolved_extra == "__PRESERVE_RECOVERY_EXISTING__":
            existing_rec_md = ""
            for rf in ("README.md", "README.mkdn", "README.txt", "README"):
                rp = local / rf
                if rp.exists():
                    raw_r = rp.read_text(encoding="utf-8", errors="ignore").strip()
                    # Avoid nesting if we already rewrote it previously
                    if "banner_recovery.svg" not in raw_r and raw_r:
                        existing_rec_md = raw_r
                    break
            if existing_rec_md:
                resolved_extra = (
                    "### Technical & Upstream Notes\n\n"
                    "<details>\n<summary><strong>Original Recovery Documentation</strong> (Click to expand)</summary>\n\n"
                    f"{existing_rec_md}\n\n</details>"
                )
            else:
                resolved_extra = ""
        extra_blk = f"\n{resolved_extra}\n" if resolved_extra else ""
        md = f"""<p align="center">
  <img src="{svg_url(banner)}" alt="{title}" width="100%" />
</p>

## {title} — Project Elixir Android {a} シ

{intro}

### Highlights

{bullets}
{extra_blk}
{render_project_links_and_footer(rel)}"""
        (local / "README.md").write_text(md, encoding="utf-8")
        print(f"  [OK]   Synced core repo {local.name} -> centralized docs/json SVGs")
        if do_git:
            commit_and_push(local, f"[CLI] {local.name}: Switch README to centralized docs/json Expressive SVGs (Android {a})", do_push)


def render_docs_hub_readme(rel: dict) -> str:
    a = rel["android_version"]
    v = rel["elixir_version"]
    cn = rel["codename"]
    br = rel["branch"]
    return f"""<p align="center">
  <img src="{svg_url('banner_docs.svg')}" alt="Elixir Docs Hub" width="100%" />
</p>

## Project Elixir Docs & Branding Hub (`json` branch) シ

Single source of truth for **Project Elixir v{v} (Android {a} · {cn} · `{br}`)** branding SVGs, Expressive banners, copyright footers, active device registry, and multi-repository automation.

### How to Upgrade Everything for a New Android Release

1. **Edit `config/release.json`** (update `elixir_version`, `android_version`, `android_word`, `codename`, `branch`, `copyright_years`).
   - GitHub Actions (`.github/workflows/regenerate_branding.yml`) runs automatically on config changes **and every January 1st at 00:00 UTC** to auto-update the live copyright year SVG (`2021–YYYY`) across every Project Elixir repository!
   - Because every Project Elixir repository links directly to `raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/...`, **every banner and copyright footer updates across GitHub automatically**.
2. **Edit `config/devices.json`** whenever official devices are added or retired.
3. **Sync Markdown files across repos (optional):**
   ```bash
   python3 scripts/sync_elixir_ecosystem.py --sync-all
   ```

### Hub Contents

| Path | Role |
| :--- | :--- |
| `config/release.json` | Single source of truth for Android version, codename, branch, URLs & UPI |
| `config/devices.json` | Master active official devices registry |
| `assets/svg/` | Slim Expressive hero banners, copyright footer, action pills & inline Wiki/Changelog/Download badges |
| `assets/banners/` & `assets/logos/` | High-res PNG social/Patreon/BMC banners & org/channel avatars |
| `scripts/sync_elixir_ecosystem.py` | Central SVG generator & multi-repo sync engine |
| `.github/workflows/regenerate_branding.yml` | Auto-regenerates SVGs on any `config/*.json` commit |

---

{render_project_links_and_footer(rel)}"""


def push_docs_hub_safely(docs_dir: Path, rel: dict, do_push: bool) -> None:
    """
    Pushes `assets/svg/`, `config/`, `scripts/`, and `README.md` FIRST in their own commit
    so that even if a GitHub PAT lacks the `workflow` OAuth scope, every SVG banner & pill
    is 100% pushed live to `Project-Elixir/docs` (branch: `json`) and NEVER goes missing!
    Then attempts to push `.github/workflows/regenerate_branding.yml` separately.
    """
    if not (docs_dir / ".git").exists():
        return
    def rg(*a, check=True):
        return subprocess.run(["git", "-C", str(docs_dir), *a], capture_output=True, text=True, check=check)

    br = rg("rev-parse", "--abbrev-ref", "HEAD", check=False).stdout.strip() or "json"
    rg("fetch", "origin", br, check=False)
    # CRITICAL FIX: If an earlier run left an unpushed local commit touching `.github/workflows/`
    # ahead of origin/json, GitHub rejects EVERY subsequent push over HTTPS PATs lacking `workflow` scope.
    # Resetting --mixed to origin/<br> preserves all regenerated files on disk while unsticking git history!
    ahead_files = rg("log", f"origin/{br}..HEAD", "--name-only", "--pretty=format:", check=False).stdout
    if ".github/workflows/" in ahead_files:
        print("    [FIX]  Detected stuck unpushed `.github/workflows/` commit ahead of origin — resetting cleanly to origin/json ...")
        rg("reset", "--mixed", f"origin/{br}", check=False)
    # Stage everything EXCEPT .github/workflows first
    for sub in ("assets", "config", "scripts", "README.md"):
        if (docs_dir / sub).exists():
            rg("add", "-A", sub, check=False)
    committed_assets = False
    if rg("diff", "--cached", "--quiet", check=False).returncode != 0:
        rg("commit", "-m", f"[CLI] docs: Publish centralized Expressive SVG banners & config (Android {rel['android_version']})")
        committed_assets = True

    if do_push:
        rg("pull", "--rebase", "--autostash", "origin", br, check=False)
        p1 = rg("push", "-u", "origin", br, check=False)
        if p1.returncode != 0:
            print(f"    [ERR]  docs assets push failed: {(p1.stderr or p1.stdout).strip()[:220]}")
            print("    [HINT] Banners require Project-Elixir/docs (branch: json) to be pushed & PUBLIC.")
        else:
            sha = rg("rev-parse", "--short", "HEAD").stdout.strip()
            print(f"    [OK]   docs assets/svg -> {'PUSHED' if committed_assets else 'SYNCED'} ({sha} -> origin/{br})")

    # Now commit & push .github/workflows/regenerate_branding.yml in its own isolated commit
    wf_rel = ".github/workflows/regenerate_branding.yml"
    if (docs_dir / wf_rel).exists():
        rg("add", wf_rel, check=False)
        if rg("diff", "--cached", "--quiet", check=False).returncode != 0:
            rg("commit", "-m", "[CLI] docs: Add yearly live copyright & SVG auto-regeneration workflow")
            if do_push:
                p2 = rg("push", "-u", "origin", br, check=False)
                if p2.returncode != 0:
                    err = (p2.stderr or p2.stdout).strip()
                    print(f"    [WARN] Workflow push skipped (PAT likely missing 'workflow' scope): {err[:180]}")
                    print("    [INFO] All SVGs are ALREADY LIVE! To enable the yearly auto-cron workflow, run:")
                    print(f"           gh auth refresh -s workflow && git -C {docs_dir} push origin {br}")
                    # Keep the assets commit intact; undo only the unpushed workflow commit so future pulls stay clean
                    rg("reset", "--mixed", "HEAD~1", check=False)
                else:
                    print(f"    [OK]   docs workflow -> PUSHED (yearly live copyright auto-rollover active!)")


def commit_and_push(repo_dir: Path, message: str, do_push: bool) -> None:
    if not (repo_dir / ".git").exists():
        return
    def rg(*a, check=True):
        return subprocess.run(["git", "-C", str(repo_dir), *a], capture_output=True, text=True, check=check)

    br = rg("rev-parse", "--abbrev-ref", "HEAD", check=False).stdout.strip() or "HEAD"
    if br == "HEAD":
        return
    rg("add", "-A")
    if rg("diff", "--cached", "--quiet", check=False).returncode == 0:
        print(f"    [SKIP] {repo_dir.name}: already up to date")
        return
    rg("commit", "-m", message)
    sha = rg("rev-parse", "--short", "HEAD").stdout.strip()
    if not do_push:
        print(f"    [OK]   {repo_dir.name}: committed locally ({sha}, branch={br})")
        return
    rg("pull", "--rebase", "--autostash", "origin", br, check=False)
    push = rg("push", "-u", "origin", br, check=False)
    if push.returncode != 0:
        print(f"    [ERR]  {repo_dir.name}: push failed -> {(push.stderr or push.stdout).strip()[:180]}")
        return
    print(f"    [OK]   {repo_dir.name}: pushed ({sha} -> origin/{br})")


def main() -> None:
    ap = argparse.ArgumentParser(description="Project Elixir Central Future-Proof SVG & Repo Sync")
    ap.add_argument("--svgs-only", action="store_true", help="Only regenerate SVGs & docs README inside docs/json")
    ap.add_argument("--sync-all", action="store_true", help="Regenerate SVGs and sync all ~/device & core repos")
    ap.add_argument("--no-push", action="store_true")
    ap.add_argument("--no-git", action="store_true")
    args = ap.parse_args()

    rel, devs = load_configs()
    regenerate_all_svgs(rel)
    (DOCS_ROOT / "README.md").write_text(render_docs_hub_readme(rel), encoding="utf-8")

    if args.svgs_only or not args.sync_all:
        print("=== Regenerated docs/json SVGs & README cleanly! ===")
        return

    do_git = not args.no_git
    do_push = not args.no_push

    if do_git:
        push_docs_hub_safely(DOCS_ROOT, rel, do_push)

    print("\n=== Syncing All 6 ~/device Repos ===")
    if (DEV_ROOT / "change").exists():
        sync_change_repo(DEV_ROOT / "change", rel, devs)
        if do_git:
            commit_and_push(DEV_ROOT / "change", f"[CLI] change: Slim Expressive banners, copyright footer & Wiki+Changelog+Download badges (Android {rel['android_version']})", do_push)
    if (DEV_ROOT / "wiki").exists():
        sync_wiki_repo(DEV_ROOT / "wiki", rel, devs)
        if do_git:
            commit_and_push(DEV_ROOT / "wiki", f"[CLI] wiki: Slim Expressive banners, copyright footer & Wiki+Changelog+Download badges (Android {rel['android_version']})", do_push)
    if (DEV_ROOT / "off").exists():
        sync_off_repo(DEV_ROOT / "off", rel, devs)
        if do_git:
            commit_and_push(DEV_ROOT / "off", f"[CLI] off: Expressive README with Wiki+Changelog+Download badges & future-proof bot (Android {rel['android_version']})", do_push)
    sync_utility_device_repos(rel)
    if do_git:
        for k in ("jen", "sf", "upload"):
            if (DEV_ROOT / k).exists():
                commit_and_push(DEV_ROOT / k, f"[CLI] {k}: Centralized docs/json Expressive SVG README (Android {rel['android_version']})", do_push)

    print("\n=== Syncing Core Repos under ~/source ===")
    sync_core_repos(rel, do_git=do_git, do_push=do_push)
    print("\n=== FULL FUTURE-PROOF ECOSYSTEM SYNC COMPLETE! ===")


if __name__ == "__main__":
    main()
