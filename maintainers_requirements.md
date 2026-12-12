<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/banner_code_of_conduct_dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/banner_code_of_conduct_light.svg" />
    <img alt="Project Elixir — Maintainers Code of Conduct" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/banner_code_of_conduct_light.svg" width="100%" />
  </picture>
</div>

<br/>

<div align="center">
  <a href="https://projectelixiros.com/download"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_monthly_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_monthly_light.svg" /><img alt="Monthly Downloads" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_monthly_light.svg" height="40" /></picture></a>&nbsp;&nbsp;<a href="https://projectelixiros.com/download"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_total_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_total_light.svg" /><img alt="Total Downloads" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_total_light.svg" height="40" /></picture></a>&nbsp;&nbsp;<a href="https://github.com/Project-Elixir"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_views_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_views_light.svg" /><img alt="Profile Views" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_views_light.svg" height="40" /></picture></a>
</div>

---

## Project Elixir | Maintainer Requirements & Code of Conduct シ

Project Elixir thrives on trust, technical discipline, and mutual respect. Every official maintainer agrees to uphold the standards below while representing the project.

> [!IMPORTANT]
> * Consistent failure to follow this Code of Conduct may result in suspension or removal of official maintainership following review by the core team.
> * The core team reserves the right to refine this Code of Conduct as the project evolves. Maintainers are responsible for staying up to date with any posted revisions.

---

### 1. Community Conduct & Professionalism

* **Respectful Representation:** Maintainers must treat users, fellow maintainers, and members of other ROM communities with courtesy and professionalism.
* **Positive Reputation:** Maintainers should maintain a trustworthy standing within their device community and represent Project Elixir constructively.
* **Zero Tolerance for Discrimination:** Sharing content, remarks, or media that demean or target individuals based on race, religion, nationality, gender, or personal beliefs is strictly prohibited.
* **Global Language:** Discussions in official global Project Elixir groups must remain in **English** so everyone can participate and receive help.

---

### 2. Maintainership & Tree Hygiene

* **Keep Trees Current:** Maintainers must keep their device, vendor, and kernel trees up to date with the latest Project Elixir Android 17 (`cb`) source changes.
* **Proper Authorship & Clean Git History:** Always preserve original commit authorship and credits. Experimental or untested work should be kept in private testing branches until ready.
* **Public Official Trees:** Once stable and released, official device trees must be hosted publicly under the `ProjectElixir-Devices` GitHub organization so builds remain reproducible and transparent.
* **Regular Monthly Releases:** Maintainers are expected to ship at least **one stable update per month**. If personal commitments or exams cause a delay, simply inform the core team in advance.
* **Major Android Version Upgrades:** When a new major Android release (such as Android 17) launches, maintainers should aim to deliver an updated build within **30 days** of source readiness, or notify the core team if additional time is needed.
* **Reproducible Builds:** Official trees must compile cleanly out of the box without undocumented local hacks.

---

### 3. Build Infrastructure & Source Confidentiality

* **Test Before Queuing Jenkins:** Verify tree changes locally or on public sources before triggering Jenkins CI builds to prevent wasted server capacity and queue bottlenecks.
* **Build Failure Limit:** To keep Jenkins queues healthy, a maintainer encountering **3 consecutive unverified build failures** in a release cycle will have queue access paused until the error is diagnosed and resolved locally.
* **Private Source Confidentiality:** Contributors granted access to private repositories or early-access trees may only build for their assigned devices on a verified, private/dedicated server — never on shared public machines or on behalf of unauthorized users.
* **Zero Tolerance for Leaks:** Leaking private source code, unreleased builds, or internal credentials will result in immediate revocation of access and permanent removal from the team.

---

### 4. Release, Branding & Donation Policy

* **Pre-Release Verification:** Every build must pass all checks in the [**Maintainer's Guide**](maintainers_guide.md) before requesting official publication.
* **Stable Official Releases Only:** Only tested, stable builds may be published to the official website. Alpha or experimental test builds belong strictly in private testing groups.
* **Official Distribution Domain:** Official release posts must link exclusively to **`https://projectelixiros.com/download`** — never to third-party file hosts, ad-walled link shorteners, or custom redirects.
* **No Unauthorized Source Changes:** Modifying core ROM source code without prior core team approval is strictly prohibited and will lead to immediate removal.
* **Official Release Banners:** Use the official release banner provided by the core team for each update unless your device community has an approved custom theme format.
* **Timely Community Posts:** Share your official release announcement in your device community within **24–48 hours** of publication on the official channel (up to 2 reminders will be issued before a device is reviewed for inactivity).
* **Transparent Donation Policy:**
  * Never alter or remove Project Elixir's official source support section from release templates.
  * Maintainers who build on their **own personal hardware/servers** may include their own donation link alongside the official support links, provided their device community permits donations.
  * Maintainers building exclusively on **Project Elixir-provided build servers** must not solicit personal donations for those builds.
  * If a specific device community prohibits donation links altogether, omit all donation links in that community to respect local group rules.

---

### 5. Maintainer Rights & Due Process

* **Dignity & Respect:** Every maintainer has the right to be treated fairly, respectfully, and as a valued teammate.
* **Voice & Participation:** Maintainers have the right to share feedback, propose improvements, and participate in team polls and decisions.
* **Voluntary Step-Down:** Any maintainer may step down or take an extended break at any time on good terms by notifying the core team.
* **Fair Hearing:** In the event of any serious dispute or accusation, the maintainer has the right to present their side directly to the core team before any final disciplinary action is taken.

---

### 6. Official Group Moderation

* **Moderator Eligibility:** Active maintainers in good standing may be granted moderation permissions in official groups after **1–2 months** of consistent maintainership (at the core team's discretion; eligible maintainers may politely request a review if overlooked).
* **Fair Enforcement:** Moderators are expected to apply warnings, mutes, and bans proportionally, calmly, and consistently in accordance with official group rules.

---

### Project Links

<p align="left">
  <a href="https://projectelixiros.com"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/website_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/website_light.svg" /><img alt="Official Website" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/website_light.svg" height="40" /></picture></a>&nbsp;&nbsp;<a href="https://projectelixiros.com/team"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/team_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/team_light.svg" /><img alt="Meet the Team" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/team_light.svg" height="40" /></picture></a>&nbsp;&nbsp;<a href="https://projectelixiros.com/download"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/downloads_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/downloads_light.svg" /><img alt="Download Builds" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/downloads_light.svg" height="40" /></picture></a><br/>
  <a href="https://projectelixiros.com/changelog"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/changelog_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/changelog_light.svg" /><img alt="Changelog" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/changelog_light.svg" height="40" /></picture></a>&nbsp;&nbsp;<a href="https://t.me/Elixir_Updates"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/tg_updates_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/tg_updates_light.svg" /><img alt="Telegram Updates" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/tg_updates_light.svg" height="40" /></picture></a>&nbsp;&nbsp;<a href="https://t.me/Elixir_Discussion"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/tg_group_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/tg_group_light.svg" /><img alt="Support Group" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/tg_group_light.svg" height="40" /></picture></a>
</p>

### Support Project Elixir

Project Elixir is independently maintained and community-driven. Support ongoing development and server infrastructure:

<p align="left">
  <a href="https://www.patreon.com/join/uglykid24"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/patreon_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/patreon_light.svg" /><img alt="Patreon · Early Access" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/patreon_light.svg" height="40" /></picture></a>&nbsp;&nbsp;<a href="https://www.buymeacoffee.com/uglykid"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/bmc_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/bmc_light.svg" /><img alt="Buy Me a Coffee" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/bmc_light.svg" height="40" /></picture></a>&nbsp;&nbsp;<a href="https://www.paypal.me/uglykid24"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/paypal_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/paypal_light.svg" /><img alt="PayPal" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/paypal_light.svg" height="40" /></picture></a>
</p>

**UPI ID** *(click the copy button on the right to copy directly to clipboard)*

```text
dwarmachine24@oksbi
```


---

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/banner_copyright_dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/banner_copyright_light.svg" />
    <img alt="Project Elixir Copyright — Android 17" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/banner_copyright_light.svg" width="100%" />
  </picture>
</div>
