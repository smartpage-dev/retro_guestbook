> **Current release: 1.0.0-rc.1 / Android versionCode 20 — pressure-test candidate.** Start with [RC pressure-test and deployment guide](docs/RETROBOOTH_V100_RC_PRESSURE_TEST_ZH.md). Earlier sections below are historical (v0.9.x); current RC guide takes precedence. Do not uninstall/clear data, mix old cloud/clients, or use for unattended real events before physical acceptance.

### v0.9.10 Android Lint Hotfix 3 (2026-11-30)

Source-only fix for the GitHub Actions `:app:lintDebug` `WrongConstant` failure in the Android SAF USB folder backup permission calls. Use the complete ZIP, then GitHub Desktop commit verification and new Build Android APK run. See `docs/RETROBOOTH_V010_ANDROID_LINT_HOTFIX3_ZH.md`. App version and Hostinger cloud unchanged. Actual Android lint/USB/signing compatibility still need GitHub/hardware acceptance.


## GitHub Preflight Hotfix 2 (Commit manifest safeguard)

- Full root ZIP retains the v0.9.10-alpha.1 Android/Web code; adds `VERIFY_GITHUB_COMMIT.cmd` after GitHub Desktop Commit and before Push.
- `RELEASE_SOURCE_SHA256.json` and `MANIFEST_SHA256.json` must be included in the actual Git HEAD, not only copied/staged locally.
- See `docs/RETROBOOTH_V010_PREFLIGHT_HOTFIX2_ZH.md`. Hostinger PHP unchanged.

**v0.9.10 Preflight Hotfix 1 (2026-11-29):** Use the complete ZIP and `SYNC_TO_GITHUB.cmd` to repair GitHub source. For duplicate QrTicket.java failures, see `docs/RETROBOOTH_V010_PREFLIGHT_HOTFIX1_ZH.md`. Runtime version 0.9.10-alpha.1 / Android versionCode 19 unchanged.

> **v0.9.10-alpha.1 (28 Nov 2026):** Android Admin 09 now supports selecting an additional USB/local folder with persistent Android SAF permission, idle-time copied videos, retry and SHA-256 verification. IndexedDB remains the original. Hardware USB/Android acceptance is still pending; see `docs/RETROBOOTH_V010_USB_BACKUP_ZH.md`.

# RetroBooth v0.9.10-alpha.1 — Android/Windows + Hostinger PHP Cloud

**Current full source ZIP:** build target Android `versionCode 19`, unchanged package ID `studio.luce.retrobooth.preview`, GitHub Actions for Android APK / Windows EXE / source preflight / full verification. **ZIP contains source, not compiled APK/EXE.** Keep existing signing identity to upgrade without uninstalling or losing stored videos.

**New in v0.9.10:** Android Admin 09 selects a second local/USB folder using Android's system picker; original IndexedDB recordings remain intact. Automatic backup copies only new current-event recordings by default. An explicit EVENT BACKUP SCOPE lets staff review the time range and include earlier current-event clips when USB is connected after the event; previous clients' clips are excluded. Each copied video is checked by SHA-256 on the USB. Native USB/Android acceptance is pending.

**Preserved from v0.9.9:** 03 Mustard Portable TV, 04 Rusted Industrial TV, 05 Walnut Console TV are independently designed antique TV shells; 01 Modern CRT and 02 Heritage TV remain visually unchanged. Default recorded canvas 360p at **24fps target**; 8/10/12/15/18/20/24/30/Auto and 360p/540p/720p remain selectable. Hardware frame rate not guaranteed.

**Preserved from v0.9.8:** bilingual Cantonese/English private Guest page; cloud Event Master and slideshow permission boundaries; editable TV panel text; printer journal/QR photo tickets; six receipt templates; native Bluetooth Classic SPP 58mm portrait raster pilot. Real Bluetooth printer paper, actual camera and MediaRecorder, hosted PHP and installable APK/EXE are **not physically validated in this source archive**.

**Full Cantonese setup and limits:** [docs/RETROBOOTH_V099_ANTIQUE_FPS_ZH.md](docs/RETROBOOTH_V099_ANTIQUE_FPS_ZH.md). Back up cloud private `config.php` and `data/`; deploy only the separate code-only Hostinger ZIP and preserve all recordings, IDs, permissions and credentials.

---

## Historical release notes (do not follow previous patch installation steps)

# RetroBooth v0.9.7/0.9.8 history — Cloud Event Master, Private Slideshow and Five CRT Frames (27 Nov 2026)

This is a **source build candidate**, not an APK/EXE or a validated production service.

## What is new

- Hostinger **PHP** Cloud is the event master for title/date, durations, countdown, look, ticket receipt and QR settings. Connected Android v0.9.10 devices check for revisions **only while idle**; camera/microphone/Bluetooth printer pairing stay local. Requires both updated Hostinger cloud files **and** a rebuilt Android APK.
- Cloud Admin prevents same-name active event duplication, displays explicit saving states and toggles, distinguishes **reserved** QR slots from **ready** verified videos, and adds private thumbnail/photo, Play, Download, Share view-only and Browser Reprint QR Ticket. Reprint is not a remote Bluetooth printer command.
- Guest Big-screen consent and Guest Delete options are independent and **off by default**. A private slideshow includes only ready videos with explicit guest consent and staff approval (or event auto-approval after consent). No public event album.
- TV bodies: **01 Modern CRT, 02 Heritage TV, 03 Space Age Ivory, 04 Studio Broadcast, 05 Y2K Bubble**; screen filters add VHS, Sepia, Cinema, Night Vision. Shared 32-inch landscape sizing and version/Admin access safety margins.
- Private video delivery, QR ticket photo still, SPP ticket printer, local-first capture unchanged from v0.9.6 except for new Cloud-controlled event options. All clips remain private by default.

## Download / setup

Use the **one full GitHub repository ZIP**, not a mixture of legacy patches. `SYNC_TO_GITHUB.cmd` stages all required paths into an existing GitHub Desktop clone; review/commit/push, confirm Source Preflight green, then manually run the independent Android/Windows workflows. **Android versionCode 16** (same package ID; keep same signing key to preserve local clips).

For Hostinger, deploy only the separate **v0.9.10 PHP Cloud Update ZIP**. Back up and **preserve** the current `retrobooth_private/config.php` and `retrobooth_private/data/`. Update the two public and private code trees, including hidden `.htaccess`; do **not** upload GitHub source/ZIP or any credentials to `public_html`. Hostinger needs PHP 8.2+, HTTPS and outside-public private storage, **not** Node.js.

See `docs/CLOUD_EVENT_MASTER_V097_ZH.md` for step-by-step Cantonese instructions and security/real-device limitations.

---

## Historical v0.9.6 baseline notes (DO NOT follow old PATCH installation steps)

# RetroBooth v0.9.6 — Direct Receipt-Designer Test Print & 4:3 / 16:9

New in **Admin → 04 / RECEIPT DESIGN**: photo aspect selector (4:3 default / 16:9), direct **Test print PHOTO + QR** and **Test print QR only** buttons. Hardware transport is Android paired/pinned Bluetooth Classic secure SPP and native ESC/POS. The on-screen preview is richer than the native print layout; logos/Chinese fonts are not yet physically printed. Test QR is deliberately non-working; printer write success is **not paper confirmation**. See `docs/RECEIPT_PRINT_V096_ZH.md`.

**Build:** merge the PATCH into the v0.9.5 repository or use this FULL ROOT package, commit/push `main`, run **RetroBooth - Build Android APK**. Download `RetroBooth-v0.9.6-Android-TEST.apk` from the successful Actions run. Android versionCode **15**; same app ID and signing-key requirements. Windows workflow remains independent with no Bluetooth printer adapter.

---

# RetroBooth v0.9.5 — Android 58mm Photo + QR Ticket Pilot

The latest incremental change adds a REAL printer write path for a **384-dot monochrome guest still + ESC/POS model-2 QR** through the existing Android secure Classic-Bluetooth SPP adapter. It also saves a separate countdown snapshot at **T-2 seconds by default** (Admin > Receipt Design: T-1/T-2/T-3). An immediate **LIVE Photo + QR TEST** in Admin uses the camera and a clearly non-working diagnostic URL. Manual printing of a saved cloud clip prints its frozen countdown still and exact private QR. QR-only receipts remain supported.

**Hardware caveat:** source code and simulated transport are testable here; there is NO evidence yet that your specific 58mm ticket printer accepts ESC/POS `GS v 0` graphics or prints the QR correctly. No BLE, Android USB, Windows printer driver, logo, CJK text, or auto cutter has been added. Paper is *never electronically confirmed*. The screen QR is retained for photo tickets even when bytes are written. The native journal still blocks duplicate automatic sends and does not contain guest URLs or photo bytes.

**Build:** copy this archive's files into the GitHub repository root; retain `.github` and existing private/runtime configuration OUTSIDE the repository. Run **RetroBooth - Build Android APK**; download `RetroBooth-v0.9.5-Android-TEST.apk` from a SUCCESSFUL job (not Evidence/unsigned). Android versionCode 14, same app ID. Use the same signing key for upgrades. The Windows EXE workflow is independent and unchanged in hardware capabilities.

**User instructions:** [docs/QR_PHOTO_TICKET_V095_ZH.md](docs/QR_PHOTO_TICKET_V095_ZH.md). Real-phone, actual paper, printed QR scan, recording/audio, and 32-inch Android screen acceptance remain necessary before an event.

---

# RetroBooth v0.9.5-alpha.1 — Modern CRT fit + TV cabinet

**New:** 01 Modern CRT now uses the exact same viewport/cabinet/panel geometry, inset and responsive size rules as 02 Heritage television. Modern graphite casing with silver bevel and colour-film CRT treatment. Right-side five-tap Admin/version control remains inside the picture-safe area. 02 Heritage TV styling is intentionally unchanged.

Android versionCode **13** (same app ID and same signing requirements). Build Android and Windows from independent GitHub Actions. Full details: `docs/MODERN_CRT_V094.md`. Test report: `docs/V094_TEST_REPORT.md`.

# RetroBooth v0.9.3 - Independent Android Camera / Microphone recovery

Android Admin Device Check now supports separate **Apply Camera (live video preview, no mic required)**, **Apply Microphone**, **Release microphone only** and **Stop both**. The combined convenience button performs two sequential independent requests. No guest recording without both working. Native manifest adds MODIFY_AUDIO_SETTINGS, and runtime permission prompts no longer pause WebView media capture prematurely. See `docs/ANDROID_MEDIA_V093.md`. Not hardware validated.

# RetroBooth v0.9 - Android and Windows build repository

**Start with [START_HERE.md](START_HERE.md).** Three independent manual GitHub Actions workflows build Android TEST APK, Windows installer/portable EXE, and full verification separately. Native binaries are generated by successful CI jobs, not bundled in this source archive.

The common interface retains Edge-to-edge CRT / Heritage TV, film and soft-mono webcam treatment, one-action fixed-duration capture, local save, timed QR, and opt-in private PHP cloud delivery. Hostinger is separate from the local APK/EXE; no hosting credentials are baked into builds.

## Targets

| Target | Included | Not implied |
|---|---|---|
| Android | Bundled WebView app; secure SPP QR-only pilot; local and cloud flow | Physical printer/camera acceptance; photo raster; crash-proof storage |
| Windows | Electron shell; webcam/mic; native file export; per-account profile; cloud; timed QR | Bluetooth/USB/RAW printing; Chrome data migration; publisher signature |
| Web/cloud | Existing static/local tools and private PHP backend | Automatic deployment or remote projector |

## Build on GitHub

Copy project CONTENTS including `.github` into repository root, push to default branch, then Actions > **RetroBooth - Build Android APK** OR **RetroBooth - Build Windows EXE** > Run workflow. Native builds are independent of the long **RetroBooth - Full Verification** job; run full verification separately before event use. Windows ARM64 is opt-in. Program artifacts are separate from Evidence and unsigned developer artifacts.

- Android output: `RetroBooth-v0.9-Android-TEST.apk`
- Windows output: `RetroBooth-0.9.0-alpha.1-Windows-x64-Setup.exe` and `...-Portable.exe`
- Workflows: `.github/workflows/build-android.yml`, `build-windows.yml`, `verify-all.yml`

A successful build is not event readiness. Follow the guide's device acceptance routine. No GitHub account was accessed or deployment performed while preparing this package.

## Developer commands

```sh
npm run desktop:prepare
npm test
npm run test:native-core
npm run desktop:install
npm run desktop:start
# On a Windows development machine:
npm --prefix desktop run package:win:x64
# Web packages and editable source archive:
npm run package:web
npm run package:source
```

Root build/tests use Node built-ins. Desktop installation needs registry access. Direct Electron/build-tool versions are pinned; the first CI run generates a resolved npm lockfile. Review and commit the `desktop/package-lock.json` from Windows Evidence for subsequent `npm ci` builds. It was not fabricated offline.

## Preservation and security

- Android app ID and browser database/schema retained; versionCode 9. Keep the existing signing identity for upgrades.
- New Windows origin `retrobooth://app`; profile `%APPDATA%/Luce RetroBooth`. No automatic import of Chrome/Android clips. Installed/portable share the same Windows-user profile.
- Restrict desktop to bundled assets, origin-bound narrow IPC and one explicitly approved HTTPS cloud host. Node is not exposed to the renderer. No TLS/CORS bypass.
- For an existing cloud, add the exact desktop origin to private `corsOrigins`; preserve keys, data and all other required origins. Create a separate device credential per installation.
- No background auto-updater or automatic deployment; no private keys, recordings or live cloud config in source. End-user devices do not need Node/JDK for the generated apps.
- Native media durability remains WebView/Chromium/IndexedDB, not process-kill-safe recording. Export and verify independent copies.

## Documentation

- [Build and running guide](docs/SETUP_AND_RUNNING_GUIDE.md)
- [Windows quick start](docs/WINDOWS_QUICK_START.md)
- [Android quick start](docs/ANDROID_QUICK_START.md)
- [Android signing](docs/ANDROID_SIGNING.md)
- [Migration / rollback](docs/MIGRATION_AND_ROLLBACK.md)
- [Current test report](docs/TEST_REPORT.md)
- [Official platform references](docs/PLATFORM_REFERENCES.md)

Detailed unchanged cloud and Android printer operation is preserved in `history/v0.8/SETUP_AND_RUNNING_GUIDE.md`; its old version/build names are historical. Current build names are in this README and the v0.9 guide.

## Android camera hotfix (v0.9.1)

See `docs/ANDROID_CAMERA_TROUBLESHOOTING.md`. The Android build has versionCode 10; the same application ID is retained. Both platform workflows remain independent. No real Android camera has been validated by the synthetic tests.

> **v0.9.6 GitHub source sync (26 Nov 2026):** When repairing an incomplete GitHub repository, use the one canonical FULL ROOT ZIP and `SYNC_TO_GITHUB.cmd`; never mix incremental patches. See `docs/ONE_TIME_GITHUB_SOURCE_SYNC_ZH.md`. Four independent GitHub workflows include an automatic fast source preflight on push.
