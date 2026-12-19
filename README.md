<p align="center">
  <img src="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/banner_docs.svg" alt="Elixir Docs Hub" width="100%" />
</p>

## Project Elixir Docs & Branding Hub (`json` branch) シ

Single source of truth for **Project Elixir v7.0 (Android 17 · Cinnamon Bun · `cb`)** branding SVGs, Expressive banners, copyright footers, active device registry, and multi-repository automation.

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

### Project Links

<p>
  <a href="https://projectelixiros.com"><img src="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_website.svg" alt="Official Website" height="38" /></a>&nbsp;
  <a href="https://projectelixiros.com/team"><img src="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_team.svg" alt="Meet the Team" height="38" /></a>&nbsp;
  <a href="https://projectelixiros.com/download"><img src="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_download.svg" alt="Download Builds" height="38" /></a><br/>
  <a href="https://projectelixiros.com/changelog"><img src="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_changelog.svg" alt="Changelog" height="38" /></a>&nbsp;
  <a href="https://t.me/Elixir_Updates"><img src="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_updates.svg" alt="Telegram Updates" height="38" /></a>&nbsp;
  <a href="https://t.me/Elixir_Discussion"><img src="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_support.svg" alt="Support Group" height="38" /></a>
</p>

### Support Project Elixir

Project Elixir is independently maintained and community-driven. Support ongoing development and server infrastructure:

<p>
  <a href="https://www.patreon.com/ProjectElixir"><img src="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_patreon.svg" alt="Patreon Early Access" height="38" /></a>&nbsp;
  <a href="https://projectelixiros.com/donate"><img src="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_bmc.svg" alt="Buy Me a Coffee" height="38" /></a>&nbsp;
  <a href="https://projectelixiros.com/donate"><img src="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_paypal.svg" alt="PayPal" height="38" /></a>
</p>

UPI ID *(click the copy button on the right to copy directly to clipboard)*

```text
dwarmachine24@oksbi
```

---

<p align="center">
  <img src="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/footer_copyright.svg" alt="Project Elixir Copyright Banner" width="100%" />
</p>
