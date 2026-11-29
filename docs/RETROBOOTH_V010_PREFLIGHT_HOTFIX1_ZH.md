# RetroBooth v0.9.10 — Preflight Hotfix 1 (FULL GitHub Source)

**呢份係完整、可重新同步嘅 0.9.10-alpha.1 GitHub Source；唔係 incremental patch。** 日期：2026-11-29。Android `versionCode 19`、App package、簽署、功能及 Hostinger PHP 程式均保持原樣。唔含已編譯 APK。

## 點解上次 Preflight 失敗？

由 GitHub Actions log 確認：218 個來源檔案 SHA-256 + Git index 核對 PASS；USB 測試 PASS；但 `npm run test:native-core` 嘅 `javac` 預設會由 GitHub Repository 根目錄搜尋 Java 原始碼。如果舊 Repository 額外有 `QrTicket.java` 放喺根目錄，就會同正式 package `studio.luce.retrobooth.printing.QrTicket` 重複而停機。

**唯一正式位置：** `android\app\src\main\java\studio\luce\retrobooth\printing\QrTicket.java`。本 ZIP 內確定有此檔案，連埋另外 3 個同資料夾嘅 Java class。

## 呢次修正

1. Java Core Test 改成明確嘅空 `-sourcepath`，只編譯正式 4 個核心檔案 + 2 個測試檔案，根目錄舊檔唔會再被誤讀。
2. `SYNC_TO_GITHUB.cmd` 可識別及清除**唯一已確認嘅根目錄重複 `QrTicket.java`**，包括你已經手動刪除但未 Commit 嘅情況。亦可還原你誤刪嘅**正式 `printing/QrTicket.java`**。
3. 同步器只容許上述已知清理狀態，其他未 Commit 改動一律停止，避免覆蓋工作或私人資料。`check-release-integrity.mjs` 額外檢查根目錄唔可以殘留呢份舊檔（包括 Git Index 內）。
4. 新增 regression test，驗證有舊 root `QrTicket.java` 都唔會令 Java Core Test 出錯。

## Windows GitHub Desktop 安全更新（唔好刪除成個 Repository）

1. 將本 ZIP **解壓到 Downloads 等 Repository 以外**，唔好直接拖曳檔案落 `.git` 位置。
2. 開 GitHub Desktop，Repository `smartpage-dev/retro_guestbook`，Branch `main`。Fetch origin / Pull origin。**如有未 Commit 嘅其他更改，先備份、Commit 或 Stash。**
3. 如果 `QrTicket.java` 之前已手動喺根目錄刪除但未 Commit，可以保留為 Deleted。只要冇其他未提交檔案，更新版同步器會處理佢。
4. 用新 ZIP 內嘅 `SYNC_TO_GITHUB.cmd`；輸入：

   `C:\Users\user\OneDrive\Documents\GitHub\retro_guestbook`

5. Dry Run 應列出 `Branch: main`、`Legacy root QrTicket.java: ...`、`Official Android printing QrTicket.java: ...`。檢查後輸入 `APPLY`；應見到 `SUCCESS: canonical source is staged and verified`。
6. 打開 GitHub Desktop → Changes，確認更新同刪除舊 root `QrTicket.java`，**唔好將 signing keystore、影片或 Hostinger config.php 提交**。Commit 到 `main` → Push origin。
7. GitHub → Actions → `RetroBooth - Source Preflight (Fast)` 新 Commit 綠色通過後，先手動執行 `RetroBooth - Build Android APK`。

如果同步器報告 `Repository has OTHER local changes`，唔好強行刪除／覆蓋；先用 GitHub Desktop 釐清變更。**整個 `.git`、GitHub repo、Hostinger `data/`、Android 已保存影片都唔應該刪除。**

## 實際驗證範圍

已使用 `javac --release 17` 實際執行 Java Core 85 項 + Unicode 9 項；回歸測試亦用暫存獨立目錄放一份錯位置 `QrTicket.java`，確認相同問題唔再觸發。新版同步器再用模擬 Git repository 測試 clean/已刪除舊檔及正式 Java 檔還原情況。本版本未喺真實 GitHub runner 或 Android 裝置進行建置驗收；要以你下一次 GitHub Actions 結果確認。
