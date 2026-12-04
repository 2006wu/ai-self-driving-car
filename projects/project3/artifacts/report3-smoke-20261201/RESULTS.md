# Report 3 軟體短測 · 2026-12-01

Ubuntu Docker，develop `95d3cdd`。使用既有 YOLO 模型、原始道路檔案及合成測試輸入。所有跟隨輸出均留在軟體模擬。

| 項目 | 結果 | 紀錄 |
| --- | --- | --- |
| Project 3 完整測試 | 294 項全過、0 跳過，涵蓋 Run2 程序替身、串流、過近停止、追蹤、MOT 匯入與模擬控制 | [tests.txt](tests.txt) |
| Run1 | 原始模型載入、圖片偵測人物、120 幀道路影片追蹤、8 次取樣短效能測試皆成功 | [模型](model.txt) · [圖片](image.txt) · [影片](video.txt) · [效能](benchmark.json) |
| GUI | 對 X11 視窗注入 n 選取、r 重新確認、s 截圖、c 取消、q 離開；狀態轉移、1 張截圖與最終零指令均已查核 | [輸入](gui-input.txt) · [日誌驗證](gui-validation.txt) |
| 串流斷線 | 本機合成 MJPEG 處理 48 幀後關閉來源。程式回報 stream disconnected、退出碼 2，最後一筆模擬指令速度與轉向均為 0 | [狀態](stream/run-status.json) · [執行紀錄](smoke.txt) |
| Run2 量測 | 完整合成測試資料 PASS。GUI 重複影像演練的本機幀齡 P95 約 38.27 ms、按鍵至第一筆零指令約 0.09 ms。因缺人工身份標註，該次演練整體 FAIL；過近停止零次觸發，僅驗證日誌覆蓋 | [完整合成測試](synthetic-acceptance.md) · [GUI 演練](gui-acceptance.md) |
| 離線標註前置 | 8 幀輸入錄製、媒體與像素驗證、3 幀提取成功；三 tracker 評估器如預期拒絕產生無真值的準確率 | [資料檢查](bundle-quality.json) · [評估狀態](offline-evaluate.txt) |
| 模擬資料與圖表 | 匯出並驗證 60 筆模擬紀錄、mock transport 100 筆指令，重生 39 個報告圖表與資料檔 | [匯出](session-export.txt) · [mock](mock-body.txt) · [圖表](figures/summary.md) |
| Ubuntu 相機映射 | Compose 設定可解析 | [相機設定](camera-config.txt) |

尚未驗收實體相機、真人追蹤準確率、人工鍵盤操作、C2C 裝置端流程或車體反應。此輪沒有重跑 Mac 或呼叫線上 Gemini。
