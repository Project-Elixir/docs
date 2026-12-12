<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/banner_maintainers_guide_dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/banner_maintainers_guide_light.svg" />
    <img alt="Project Elixir — Maintainer's Guide" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/banner_maintainers_guide_light.svg" width="100%" />
  </picture>
</div>

<br/>

<div align="center">
  <a href="https://projectelixiros.com/download"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_monthly_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_monthly_light.svg" /><img alt="Monthly Downloads" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_monthly_light.svg" height="40" /></picture></a>&nbsp;&nbsp;<a href="https://projectelixiros.com/download"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_total_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_total_light.svg" /><img alt="Total Downloads" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_total_light.svg" height="40" /></picture></a>&nbsp;&nbsp;<a href="https://github.com/Project-Elixir"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_views_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_views_light.svg" /><img alt="Profile Views" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/stat_views_light.svg" height="40" /></picture></a>
</div>

---

## Project Elixir | Maintainer's Guide シ

Follow this step-by-step guide to adapt your device trees for **Project Elixir Android 17 (`cb` / `cp2a`)**, verify pre-release stability, and ship official builds smoothly through Jenkins.

> [!IMPORTANT]
> **Before You Begin**
>
> * **Jenkins CI Provided:** Official maintainers build through our Jenkins CI — do not ask for private source access unless invited by the core team.
> * **Test First:** Always test your device trees thoroughly on an unofficial/public base before queuing a Jenkins build.
> * **Optional OEM Add-ons:** Stable OEM extras such as MIUI/Leica/OOS Camera or Dolby/Viper are allowed if properly integrated and bug-free.
> * **Launcher Choice:** **Brew Launcher** is the default Project Elixir Android 17 home experience. Lawnchair or Pixel Launcher may optionally be shipped if cleanly configured.

---

### Reference Commits

* [Elixir Bringup & Official Flags](https://github.com/ProjectElixir-Devices/device_xiaomi_violet/commit/e3a09107048bd36ab1bb4c96e2e4440bc249e206)
* [Adding `vendorsetup` & Cleanup](https://github.com/ProjectElixir-Devices/device_oneplus_lemonades/commit/af9b7835b22c859f91f61a9167dfca0951a1a38e)
* [Debloating Unused Packages](https://github.com/ProjectElixir-Devices/device_xiaomi_violet/commit/364a662fdcf239a165d035512901f4f5dbe9eaac)

---

### Mandatory Pre-Release Testing Checklist

Every build **MUST** pass all checks below before requesting an official release:

| Check | Requirement |
| :--- | :--- |
| **Connectivity** | Wi-Fi, Mobile Data, Bluetooth, and Wi-Fi Hotspot work reliably |
| **Camera & Torch** | Rear/front photos, video recording, flash, and QS Torch work without crashes |
| **Audio & Media** | Speaker, earpiece, mic, wired/BT headsets, and Muzo / video playback work cleanly |
| **Elixir Updater & OTA** | Local & OTA flashing work properly on your device recovery / A/B partition layout |
| **Play Integrity** | Built-in TrickyStore + Elixir Updater integrity sync functions without device-side hacks |
| **Changelog Features** | New Essence / Android 17 source customizations listed in the changelog work properly |

---

### Submitting Source Requests or Bug Reports

* Test any requested feature or fix locally first before pinging the core team.
* Wait until active WIP source changes settle before reporting regressions.
* Submit structured bug reports with logs via our official Issue Tracker:

<p align="left">
  <a href="https://github.com/Project-Elixir/issue_tracker/issues/new/choose"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/issue_tracker_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/issue_tracker_light.svg" /><img alt="Report a Source Bug" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/issue_tracker_light.svg" height="40" /></picture></a>
</p>

---

### Adapting Your Device Tree for Project Elixir (`cb`)

#### 1. Product Makefile Flags (`lineage_<codename>.mk`)

Project Elixir Android 17 uses LineageOS-style device product makefiles (`lunch lineage_<codename>-cp2a-userdebug`). Add the applicable flags below to your `lineage_<codename>.mk`:

```makefile
# Official Project Elixir Identity (Required for Official builds)
ELIXIR_BUILD_TYPE := OFFICIAL
BUILD_USERNAME := Elixir
BUILD_HOSTNAME := Elixir

# GApps Integration (Required — Project Elixir ships GApps builds)
WITH_GMS := true

# Optional Device Flags (enable/disable only as supported by your device)
TARGET_USES_AOSP_RECOVERY := true
TARGET_BUILD_APERTURE_CAMERA := true
TARGET_FACE_UNLOCK_SUPPORTED := false
EXTRA_UDFPS_ANIMATIONS := true
FORCE_LAWNCHAIR := true
```

#### 2. Maintainer Identity Overlay (Required)

Add your maintainer name to your device's Settings overlay (`frameworks/base` or `Settings` overlay `strings.xml`):

```xml
<string name="elixir_maintainer">YourName</string>
```

#### 3. Hardware & Charging Overlays (Optional — Device-Specific)

Add only the overlays that match your device's actual hardware:

```xml
<!-- OEM Fast Charging Detection -->
<bool name="config_hasDashCharger">false</bool>
<bool name="config_hasWarpCharger">false</bool>
<bool name="config_hasVoocCharger">false</bool>
<bool name="config_hasTurboPowerCharger">false</bool>
<string name="config_oemFastChargerStatusPath" translatable="false">/sys/class/power_supply/battery/fastchg_status</string>
<string name="config_oemFastChargerStatusPath2" translatable="false"></string>
<string name="config_oemFastChargerStatusValue" translatable="false">1</string>

<!-- Audio Panel & Biometrics -->
<bool name="config_audioPanelOnLeftSide">true</bool>
<bool name="config_supportsScreenOffUdfps">false</bool>

<!-- Physical Tri-State Alert Slider (0 = Left side, 1 = Right side) -->
<bool name="config_hasAlertSlider">false</bool>
<integer name="config_alertSliderLocation">0</integer>
<string name="config_alertSliderIntent"></string>
```

---

### Official Templates & Release Workflow

> [!WARNING]
> All official maintainers **MUST** strictly follow the official templates for Wiki flashing guides, Changelogs, and OTA Pull Requests.

<p align="left">
  <a href="https://github.com/ProjectElixir-Devices/Wiki/blob/bkl/template_for_wiki.md"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/doc_wiki_tpl_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/doc_wiki_tpl_light.svg" /><img alt="Wiki / Flash Guide Template" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/doc_wiki_tpl_light.svg" height="40" /></picture></a>&nbsp;&nbsp;<a href="https://github.com/ProjectElixir-Devices/Changelogs/blob/bkl/template_for_changelog.md"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/doc_chg_tpl_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/doc_chg_tpl_light.svg" /><img alt="Changelog Template" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/doc_chg_tpl_light.svg" height="40" /></picture></a>&nbsp;&nbsp;<a href="https://github.com/ProjectElixir-Devices/official_devices/commit/ff2850392a0ba2f1392dd9b4be686a57bc83d624"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/doc_ota_tpl_dark.svg" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/doc_ota_tpl_light.svg" /><img alt="OTA PR Template" src="https://raw.githubusercontent.com/Project-Elixir/docs/json/src/btns/doc_ota_tpl_light.svg" height="40" /></picture></a>
</p>

#### Release Steps

1. **Create / Update Flashing Wiki:** Write a clear installation guide for your device including Warnings, Important Notes, Required Files, and Clean/Dirty flash instructions (reference: [`violet.md`](https://github.com/ProjectElixir-Devices/Wiki/blob/bkl/violet.md)).
2. **Submit OTA Pull Request:** Open a Pull Request to `ProjectElixir-Devices/official_devices` containing the JSON generated by the Jenkins CLI build post alongside your properly formatted device changelog.
3. **Use Only Official Download Links:** Never post third-party mirror links in device announcements — always link directly to [**projectelixiros.com/download**](https://projectelixiros.com/download).
4. **Notify Lead Developer:** Ping [**Saurav**](https://t.me/ugly_kid_af) with your build link and OTA Pull Request for final review and merge.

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
