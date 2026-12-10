# RetroBooth 1.0.0-rc.1 — 四階段整合壓力測試候選版

基準：0.9.10-alpha.1 Hotfix 3，Android versionCode 19 → 20，原有 app ID `studio.luce.retrobooth.preview`、本機資料庫名稱、WebView origin 保留。**RC 不等於商用 Release；僅在測試活動及備份後測試。**

## 1. 更新順序（不要卸載舊 APK）

1. 備份原片、現有 Android 設定、Hostinger `public_html`、`retrobooth_private/config.php` 及 `data/`；保管現有簽署 key。升級、清除 App data 或改 origin 可能失去本機 IndexedDB。匯出影片不是 App 資料完整還原。
2. 先在獨立測試站部署配套 Hostinger PHP code-only ZIP；把 `public_html/`、`retrobooth_private/app/Cloud.php` 等對應程式覆蓋，絕不覆蓋私人 config/data。確認 `/api/health`、Admin/Guest、事件設定。新 client 需要新版 server 提供 deleteReason；舊 client 仍可能把 expiry 當作刪除，勿混用有價值的原片。無需遷移 PHP schema。
3. 新 FULL Source ZIP 解壓到 repository 外；Windows Node 22+；GitHub Desktop `smartpage-dev/retro_guestbook` → `main` → Fetch/Pull，確認乾淨。執行 ZIP 的 `SYNC_TO_GITHUB.cmd`，指定 `C:\Users\user\OneDrive\Documents\GitHub\retro_guestbook`，Dry Run 通過才輸入 APPLY。Commit ALL，執行 `VERIFY_GITHUB_COMMIT.cmd` 檢查 HEAD 後 Push。勿逐個挑檔或手動重製 ledger。
4. Actions: Source Preflight Fast 綠燈 → Build Android APK (main，新 Run)。需要原有四個 RETRO_TEST_* secrets；核對 SIGNATURE.txt 與舊 APK 的 signer SHA-256，保持相同。只有全新、無客片、可丟棄的測試裝置才可選 `allow_ephemeral_demo=true`。下載 Android TEST artifact，不是 unsigned APK/AAB。Windows EXE 另跑獨立 workflow。
5. Android 首次進 Admin（版本 5 taps / CH 長按 5 秒）設 6–10 位 staff PIN；由負責人保管。原生 PIN 2 分鐘解鎖，離開 staff 畫面或背景鎖定；先確保支援最新 WebView。沒有 PIN recovery bypass，遺忘不要清除資料；獨立備份後才處理。Browser/Windows 為可選 UI PIN guard，不是 OS 級安全，勿開放 devtools 或在公共網絡暴露同源資料。

## 2. 新 Control Room / 活動管理

Admin 00 建立新 local event，或連接指定 cloud event（canonical server+event UUID），選 production、確認本機原片保存政策，按 Save operational profile；Production 要求 real camera + mic、event confirmation、storage gate。重新開機須再次驗證並 Apply Camera / Microphone；不是自動啟用所有硬件。建議 Smooth 360p/24 target/12 standby；亦可 Balanced 360p/20/8、Low Power 360p/15/6。Fixed 4:3 或 16:9；Legacy CRT/screen 保留原有外觀比例模式。Preset 不改原有 CRT look。24 是 target，並非保證成片 24。

舊片無 immutable ID 的保留於 Legacy/Unassigned；不自動歸入新活動。Library 選 Legacy 或 All Events 由 staff 核對；明確指定 exact clip ID 才可指派 local-only legacy clip。Cloud-linked legacy 需另作人工審核，不自動猜歸屬。切活動先停 cloud/USB 任務、確認新活動，使用獨立空 USB folder。事件改名不改 ID。UI scope 與資料保存不是一回事；不要刪舊片來清理畫面。

Cloud sharing expiry 預設保留本機原片至 staff 依客戶已同意的 retention 手動清理；真正 guest/admin/device erase 仍清理受控本機，原因不明的舊 server tombstone/410 quarantine，不能播放/交付。獨立 USB 副本無法遠端撤回。未加入自動本機到期清除或法律合規保證。對客戶事先說明保存政策及刪除流程。

Offline policy 可選：沒預留 QR 照錄本機，不顯示假的 online QR；復網後 Admin 07 連回**同一 cloud event**，用 Library active-event manifest 找 exact ID，按 Issue link for a saved offline clip；核對客人後手動補發，不能重用其他客戶 QR。事件真正過期勿承諾分享。先確保 upload verified 再交付。預留 QR 沒有即時 cloud upload 的保證。

## 3. USB 實測

選新空資料夾（不要選整個混用 USB 根目錄）；Admin 09 test folder write/read/rename，確認小測試項寫入、readback、rename、移除。SAF provider 可能不提供可靠剩餘空間；probe 通過不代表能放 300 段。可選擇事後 include earlier，但只同一 eventId。Copy pending；Verify all 要同時通過原片 SHA/大小、完整活動 scope、folder inventory，任何 extra / INCOMPLETE / quarantine / interrupted 皆不應視為交付完成。完整 USB 需人工確認實際播放、整個交出的磁碟沒有其他客戶資料。Probe 失敗只處理明確屬測試的 RB_PROBE_ 檔，不自動刪陌生檔。交付 manifest/report 另存（不要放入正在嚴格驗證的影片資料夾）。

## 4. 四小時 / 300 段實機驗收（建議門檻，尚未執行）

使用無客戶私人資料的測試活動。分別記錄裝置型號、Android/WebView、camera/mic、USB filesystem/容量、網路、APK signer、版本、開始時間。固定 360p/24，4:3 或 16:9。記錄每次按 Start、成功 commit、當前 eventId、錯誤、云端/USB/print 結果。保留日誌 redaction；不要傳原片、device key 或 QR secrets 給支援。

| 測試 | 操作 | 通過條件 |
|---|---|---|
| Build | Preflight/Android compile/bundle/lint/Windows smoke | 所需 workflow 綠燈、APK signer 正確 |
| 10秒 baseline | TV01–05 各3段，真人/測試音，播放 | 畫面比例固定、聲音可聽、無花屏；無 demo |
| 30/60秒 | 各3段不同 target FPS | 時長/聲音/成片正確 |
| 長跑 | 4小時或至少300段，分組每50段核對 | 0失去已成功保存的片、0錯活動、0重複 guest QR、0未授權大屏 |
| FPS/保存 | 360p/24 渲染+實際成片，按每50段統計 | 每段平均FPS建議 >=22（可按實機結果改20/15）；10秒片 finalization p95 建議 <=3s，沒有無提示丟片 |
| USB | 測試磁碟拔插、滿盤、慢速、同名兩event、額外檔/部分檔 | 原片保留；可補備份；extra/partial 不得顯示完整交付；不覆寫/刪其他客戶檔 |
| Offline | 消耗>12 QR reserve、斷網、復網 | policy允許時保存真片、無假 QR；復網明確指定正確 clip、upload完成 |
| Cloud policy | 到期、明確 guest/admin erase、舊API unknown、短暫失聯 | 到期不意外刪原片；真正 erase 生效；未知隔離；ready 不回 waiting |
| Recovery | 分別在 countdown、錄影、finalized journal寫完、save完成後中止App | 已完成本地commit及已寫finalized journal應可復原；錄影未finalize的片不保證，記錄風險；不可覆寫未解決journal |
| Staff/privacy | 錯PIN多次、離開重鎖、插USB系統picker、重開機、匯出 | guest無法進staff；manifest無token；實機驗證PIN/native bridge權限 |
| Print | QR-only/photo+QR，斷Bluetooth/缺紙、掃碼 | 真實QR正確；sent_unconfirmed不等於出紙；未知不自動重印 |
| Delivery | 活動範圍所有片完成、Verify All、電腦抽樣播放 | 逐片SHA+完整inventory，獨立USB與本機/Cloud數量對照，人工簽收 |

## 5. 成片檢查工具（Windows 或 macOS/Linux，已附 source）

裝 Python 3、FFmpeg（ffprobe 在 PATH）。在 Library active event 匯出 safe manifest，另存到 USB 以外；選全部活動影片副本的專用資料夾。Command Prompt 於解壓的 source 根目錄執行：

```cmd
python tools\pressure_video_check.py "E:\TestEvent" --manifest "C:\Temp\RetroBooth_manifest_NOT_A_VIDEO_BACKUP.json" --expected-count 300 --target-height 360 --min-fps 22 --report "C:\Temp\RC1_test_300.json"
```

報告使用實際 frame count / duration 計算平均 FPS；不是畫面 refresh rate，不宣稱完整 decode 或 audio quality。檢查 SHA、size、extra、missing、audio/video streams、height、最低 FPS；無 manifest 不證明完整事件。手工播放抽樣並聽聲。改 20/15fps preset 時調整 min-fps；每批另用唯一 report 名稱。保管報告（含檔名/雜湊）。

## 6. 尚未完成／阻止正式 Release 的限制

- 本次交付來源，不是已編譯 APK/EXE。此環境未能跑 Android SDK Lint、真 USB、BT printer、Windows native runtime、Hostinger 公網或四小時硬件壓測。四階段中的第四階段由此指南實際執行後才可驗收。
- MediaRecorder 未 finalize 前仍在記憶體，未實作 native chunk journal；只有 finalize 後的 durable recovery，仍有錄影中 kill/斷電風險。Interrupted/recovered 需員工審查，不能自動上傳/交付。
- Cloud 客端改善一次 scan 與 bounded jobs，但仍是 IndexedDB getAll + PHP 單機 JSON/flock，100 events/5000 clip records（含 tombstones）既有限額；未做大型 DB migration、native event bulk API 或 SLA。Cloud Admin 容量欄 filesystem free 不是 hosting quota。
- USB SAF cooperative pause，阻塞 provider IO 不保證即時取消；尚需真機。每個交付資料夾仍由員工建立；沒有自動整顆USB清理、MP4轉碼或自動客戶資料夾打包，不能遠端撤回獨立副本。
- Staff PIN 是 kiosk guard，非 OS/root安全；首次 enrollment 需由 staff 控制。未有 PIN recovery、角色分權。當前界面新增 Control Room 而非完整重寫所有 Admin tabs。
- 不可把 RC1 壓測候選直接當正式商用版；未達上述門檻，保存證據並修復後再測。
