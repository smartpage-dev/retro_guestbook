# RetroBooth v0.9.10 — GitHub Commit Manifest Hotfix 2

**原始版本維持：0.9.10-alpha.1，Android versionCode 19。** 今次只更新 GitHub 同步／驗證；TV、360p／24fps、USB Backup、Cloud PHP、QR Printer 等原有功能不變。冇已編譯 APK，亦冇真機驗收。

## 點解之前再失敗

GitHub Actions Run 125142447642 嘅 main commit `9af4b3b`：Checkout 成功、Node22 Java17 成功；但早期就報：`RELEASE_SOURCE_SHA256.json missing or unreadable`。完整 Hotfix 1 ZIP 包含呢個檔案，證明 GitHub commit 內容同交付完整 ZIP 唔一致。可能係 GitHub Desktop 未選全部變更；單靠呢份 log 無法確定具體操作。**唔係 `QrTicket.java` 新錯誤。**

## 安全重新同步（Windows）

1. 先確定用 `smartpage-dev/retro_guestbook` 嘅 `main`，GitHub Desktop `Fetch origin`／`Pull origin`。如果有未提交修改，先備份或正確處理，唔好 Discard。
2. 解壓 Hotfix 2 **FULL GitHub Root ZIP** 去 Downloads 等 Repository 外嘅位置（不要直接解壓覆蓋 `.git`）。
3. 雙擊新 ZIP 入面 `SYNC_TO_GITHUB.cmd`；輸入現有 clone path：`C:\Users\user\OneDrive\Documents\GitHub\retro_guestbook`；先完成 Dry Run，再輸入 `APPLY`。要見到 `SUCCESS: canonical source is staged and verified.`。
4. **GitHub Desktop → Changes**：留意 `RELEASE_SOURCE_SHA256.json` 同 `MANIFEST_SHA256.json`，確認**全部 Source changes 都已勾選**，包括這兩個檔案；`Commit to main`，**暫時唔好 Push**。
5. 雙擊新 ZIP 入面 `VERIFY_GITHUB_COMMIT.cmd`，輸入**同一個** clone path。只要有檔案冇入最新 Commit（包括兩個 Manifest），就會停同報錯。要見到 `PASS: ... all committed to HEAD`。
6. 以上通過後 **Push origin**。到 GitHub `main` 根目錄確認存在 `RELEASE_SOURCE_SHA256.json`、`MANIFEST_SHA256.json` 及正式 `android/app/src/main/java/studio/luce/retrobooth/printing/QrTicket.java`；不應有根目錄 `QrTicket.java`。
7. 用**新** Commit 運行 `RetroBooth - Source Preflight (Fast)`，綠燈先進行 Android APK Build。舊 Run 重新 Run 仍會用舊 Commit，唔好以舊失敗結果當新版本。

## 如果 Commit 檢查失敗

如果 `VERIFY_GITHUB_COMMIT.cmd` 顯示 `MISSING FROM LATEST GIT COMMIT (HEAD): ...`，返 GitHub Desktop 再將漏咗嘅檔案提交另一個 Commit（或者重新同步、Commit all），再執行驗證；**唔好只將檔案留喺 Downloads、Git Index 或你部電腦**。`GitHub Actions` 只會讀到已 Push 嘅 Commit。

## 注意

- 只同步 Source，唔會自動 Commit／Push／部署、亦唔會刪除客戶影片。
- Hostinger PHP Code **完全不變**；無須重新部署、毋須覆蓋私人 `config.php`／`data/`。
- 更新 APK 前保持同一套原有簽署 key；唔好卸載有客戶影片嘅舊 App。
- 今次驗證針對來源、測試及 Commit 一致性；真正 Android APK 編譯及 USB 實機存取仍要依賴 GitHub Actions／Android 實測。
