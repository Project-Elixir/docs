<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/banner_docs_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/banner_docs.svg" /><img src="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/banner_docs.svg" alt="Elixir Docs Hub" width="100%" /></picture>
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
  <a href="https://projectelixiros.com"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_website_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_website.svg" /><img src="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_website.svg" alt="Official Website" height="38" /></picture></a>&nbsp;
  <a href="https://projectelixiros.com/team"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_team_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_team.svg" /><img src="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_team.svg" alt="Meet the Team" height="38" /></picture></a>&nbsp;
  <a href="https://projectelixiros.com/download"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_download_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_download.svg" /><img src="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_download.svg" alt="Download Builds" height="38" /></picture></a><br/>
  <a href="https://projectelixiros.com/changelog"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_changelog_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_changelog.svg" /><img src="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_changelog.svg" alt="Changelog" height="38" /></picture></a>&nbsp;
  <a href="https://t.me/Elixir_Updates"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_updates_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_updates.svg" /><img src="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_updates.svg" alt="Telegram Updates" height="38" /></picture></a>&nbsp;
  <a href="https://t.me/Elixir_Discussion"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_support_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_support.svg" /><img src="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_support.svg" alt="Support Group" height="38" /></picture></a>
</p>

### Support Project Elixir

Project Elixir is independently maintained and community-driven. Support ongoing development and server infrastructure:

<p>
  <a href="https://www.patreon.com/ProjectElixir"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_patreon_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_patreon.svg" /><img src="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_patreon.svg" alt="Patreon Early Access" height="38" /></picture></a>&nbsp;
  <a href="https://projectelixiros.com/donate"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_bmc_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_bmc.svg" /><img src="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_bmc.svg" alt="Buy Me a Coffee" height="38" /></picture></a>&nbsp;
  <a href="https://projectelixiros.com/donate"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_paypal_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_paypal.svg" /><img src="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/btn_paypal.svg" alt="PayPal" height="38" /></picture></a>
</p>

UPI ID *(click the copy button on the right to copy directly to clipboard)*

```text
dwarmachine24@oksbi
```

---

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/footer_copyright_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/footer_copyright.svg" /><img src="https://raw.githubusercontent.com/Project-Elixir/docs/json/assets/svg/footer_copyright.svg" alt="Project Elixir Copyright Banner" width="100%" /></picture>
</p>
