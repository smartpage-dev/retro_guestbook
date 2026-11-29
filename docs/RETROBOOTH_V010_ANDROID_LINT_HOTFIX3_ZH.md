# RetroBooth v0.9.10 — Android Lint Hotfix 3 (2026-11-30)

**Version remains `0.9.10-alpha.1` / Android `versionCode 19`.** This is a source-only Android build fix, not a new feature or signed APK. Hostinger PHP is unchanged. Build failures in `logs_125300362497.zip` are the basis for this change.

## What the latest GitHub Actions run proved

- `Canonical source release integrity`: **PASS** — 223 tracked source hashes and committed HEAD from Hotfix 2.
- Repository preflight and core tests: **passed**.
- Gradle `:app:assembleDebug`, `:app:assembleRelease` and `:app:bundleRelease`: executed successfully.
- Gradle `:app:lintDebug`: **FAILED** with `WrongConstant` in `NativeBackup.java:132` (two lint errors and eleven warnings were reported). Thus no installable APK artifact was uploaded.
- Signing secrets were absent: the workflow chose **ephemeral debug signing**. The resulting APK, even if built, may not update a previously signed installation without deleting its app data. Do not uninstall the existing app merely to install this build.

## Patch

`android/app/src/main/java/studio/luce/retrobooth/NativeBackup.java` now checks the returned grant mask for both read and write and passes **explicit, recognized** `Intent.FLAG_GRANT_READ_URI_PERMISSION | Intent.FLAG_GRANT_WRITE_URI_PERMISSION` to `ContentResolver.takePersistableUriPermission` and the corresponding cleanup `releasePersistableUriPermission`. Passing a runtime-computed `int flags` directly triggered Android Lint's `@UriPermissionFlag` type check. No broad storage permissions, data deletion, or change of clip backup scope were introduced.

A Node regression test was added to `tests/usb_backup.test.cjs` and runs under `npm test`; it verifies the picker grant guard and both explicit API calls. It cannot replace real Android Lint.

## Installation via GitHub Desktop

1. **Save important Android recordings** and do not uninstall the existing APK. Ensure its original signing key is available before updating.
2. Download the **Hotfix 3 FULL GitHub Root ZIP**, extract to a folder OUTSIDE the local GitHub clone.
3. GitHub Desktop: select `smartpage-dev/retro_guestbook`, branch `main`; Fetch/Pull latest. Resolve any unrelated uncommitted changes safely (do not Discard blindly).
4. Run `SYNC_TO_GITHUB.cmd` from the newly extracted Hotfix 3 ZIP; paste `C:\Users\user\OneDrive\Documents\GitHub\retro_guestbook`. Review Dry Run and type `APPLY` when asked.
5. In GitHub Desktop, select ALL changes (including `RELEASE_SOURCE_SHA256.json` and `MANIFEST_SHA256.json`), Commit to `main` (e.g. `RetroBooth v0.9.10 Android Lint Hotfix 3`). **Before Push**, run new `VERIFY_GITHUB_COMMIT.cmd` from the same ZIP and require `PASS: ... all committed to HEAD`.
6. Push origin. Run **NEW** `RetroBooth - Source Preflight (Fast)` from `main`; if green, run **NEW** `RetroBooth - Build Android APK` from `main`.
7. Confirm `:app:lintDebug` passes and installable `RetroBooth-v0.9.10-Android-TEST.apk` is uploaded. If lint still reports errors, download the Android lint/build evidence artifact (`lint-results-debug.html` or `.txt`) plus new logs. Two errors were reported but the uploaded logs only exposed the first; passing Android Lint has not yet been demonstrated for this Hotfix.

**This is a source-only hotfix.** No new cloud deployment or Event reset is needed; do NOT overwrite Hostinger `retrobooth_private/config.php` or `data/`.  USB storage/mount stability, signing upgrade compatibility and 360p/24fps performance require real Android verification.
