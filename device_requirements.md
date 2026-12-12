<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/banner_device_reqs_dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/banner_device_reqs_light.svg" />
    <img alt="Project Elixir — Official Device Requirements" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/banner_device_reqs_light.svg" width="100%" />
  </picture>
</div>

<br/>

<div align="center">
  <a href="https://projectelixiros.com/download"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_monthly_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_monthly_light.svg" /><img alt="Monthly Downloads" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_monthly_light.svg" height="40" /></picture></a>&nbsp;&nbsp;<a href="https://projectelixiros.com/download"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_total_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_total_light.svg" /><img alt="Total Downloads" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_total_light.svg" height="40" /></picture></a>&nbsp;&nbsp;<a href="https://github.com/Project-Elixir"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_views_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_views_light.svg" /><img alt="Profile Views" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_views_light.svg" height="40" /></picture></a>
</div>

---

## Project Elixir | Official Device Requirements シ

Every device shipped officially under **Project Elixir Android 17 (Cinnamon Bun)** must meet the technical standards below to guarantee reliability, security, and a consistent user experience.

> [!NOTE]
> The key words **"MUST"**, **"MUST NOT"**, **"REQUIRED"**, **"SHOULD"**, **"SHOULD NOT"**, **"RECOMMENDED"**, **"MAY"**, and **"OPTIONAL"** in this document are to be interpreted as described in [RFC 2119](https://datatracker.ietf.org/doc/html/rfc2119).
>
> Any exception to these requirements **MUST** be reviewed and approved in advance by the Project Elixir core administration team.

---

### 1. Architecture & Platform Base

* **64-Bit Only:** The device **MUST** run an ARM 64-bit (`arm64-v8a`) software base. ARM 32-bit devices are no longer supported.
* **Clean Target Bringup:** The device **MUST** build cleanly on Android 17 (`cb` / `lineage_<codename>-cp2a-userdebug`) without requiring invasive framework or core source hacks.

### 2. SELinux & Security

* **SELinux Enforcing:** The device **MUST** boot and operate with **SELinux Enforcing** for all official/stable releases. SELinux Permissive **MAY** only be used temporarily during early internal bringup or beta testing with core team approval.
* **No Custom Spoofing Hacks:** The device **MUST NOT** hardcode spoofed Pixel fingerprints, fake props, or Play Integrity workarounds in device trees or vendor blobs. Project Elixir Android 17 handles Play Integrity natively through its built-in TrickyStore, Keystore2 post-processor, Device RKP, and automated Elixir Updater stack.

### 3. Hardware Feature Parity

* **Complete Stock Parity:** All hardware features functional on the stock OEM ROM **MUST** work properly on Project Elixir (including cameras, biometrics/UDFPS, audio, Bluetooth, Wi-Fi/hotspot, sensors, GPS, vibration, and IR blaster where present).
* **Documented Exceptions:** Carrier-restricted VoLTE/IMS edge cases and OEM-locked NFC payment quirks **MAY** be exempted only when documented transparently and approved by the core team.

### 4. Encryption & Storage Integrity

* **Enforced Encryption:** The device **MUST** keep storage encryption enabled and enforced matching stock behavior.
* **File-Based Encryption (FBE):** Modern Android 17 devices **MUST** use File-Based Encryption (FBE). Converting a device from FDE to FBE is acceptable; downgrading from FBE to FDE is **strictly prohibited**.
* **Updatable APEX Compatibility:** Legacy devices with older kernels or non-standard encryption setups **MUST NOT** enable broken updatable APEX / Google Play System Update configurations that cause bootloops or instability.

### 5. Tree Hygiene & Zero Bloat

* **No Unused Assets or Placebo Tweaks:** Device trees **MUST NOT** include unused overlays, unbuilt or broken packages, obsolete Android flags, placebo performance scripts, or unauthorized third-party bloat.
* **Minimal Source Patches:** Required framework or platform fixes **SHOULD** be minimal, clean, well-tested, and submitted to the core team rather than maintained as unreviewed hacks.

---

### Ready to Apply?

Once your device meets every requirement above, continue to the [**Maintainer's Guide**](maintainers_guide.md) and [**Maintainers Code of Conduct**](maintainers_requirements.md).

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
