# 原始 README 對照結果

原始 JLL 筆記的 Docker 對照如下：

| 原始步驟 | 目前結果 |
| --- | --- |
| Python 3.8 | 已完成，container 內為 3.8.10 |
| Poetry 1.3.2 | 已完成 |
| openpilot v0.9.1 | 已完成，固定 tag checkout |
| submodules | 已初始化並驗證 |
| Linux / Qt dependencies | 已寫入 Dockerfile 並驗證 |
| SCons build | 官方基底有歷史成功紀錄；目前 tools092 overlay 的乾淨實際重建尚未驗證 |
| UI | 已完成，VNC/noVNC 可顯示 |
| 官方 replay | 官方備份版 demo qcamera 跨容器顯示成功 |
| tools092 / replayJLL | 原版保存；相容版 JLL 目標編譯成功。Taiwan 與 USA demo 均已在 VNC 顯示道路 |
| dataB6 | ZIP 與解壓 129 files 已驗證；教授沒有 Replay 要求 |
| aJLL | host external/aJLL 已保存，REFERENCE / ARCHIVE，無目前 runtime 依賴 |

目前官方 Replay、Taiwan JLL 與 USA JLL demo 均已顯示道路畫面。
Python 實際是 3.8.10，文件示範是 3.8.20；目前以 Docker 隔離取代 sconsvenv。
兩容器已有 healthcheck，且本次反覆冷啟動後都達到 `healthy`。
display 對 Xvfb 啟動加入就緒檢查和重試；最初一次失敗的根因仍未完整確定，
因此只能說目前冷啟動驗證通過，不能保證未來永不重啟。
清理分類與候選大小見最新稽核；本次未刪教授資料、images、volumes 或 cache。
驗證時曾重新建立本專案容器與 network，持久化資料保留。

Project 2 最新補充（2026-10-16）：已核對 `gemini-3.5-flash-lite` 的 Diagnosis 與
Taiwan/best Unified 指定工具成功實測，包括來源、數值與單張影像措辭，修正稿另存。
原始回答保留；結果不代表跨樣本可靠度、自主選工具或駕駛品質驗證。見
[內容核對](../../reports/evidence/project2/Agent-Content-Review-20261016.md)及 audit §48。

Project 3：YOLO 圖片／影片、kalman_iou／tracker benchmark、MOT/CVAT 匯入及
`evaluate --trackers all`、latest-frame webcam/network stream、PID 模擬、
`p3_control_dataset/1.0`、ridge/MLP BC、SafetySupervisor 1.0 m width-based too-close
stop（不能倒車）、mock/dry-run body interface（watchdog、e-stop latch、rate/accel
limits）、Run2 匯出／pipeline 量測 checklist、Report 3 圖表工具已完成。
Mac Docker 293 項和 Ubuntu Docker 294 項皆通過、零跳過，對應不同版本的紀錄。
Comma 隔離台架已驗證 Run2 的 Wi-Fi／SSH、即時相機、裝置 UI 和模型預測路徑。
2026-12-05 完成 Report3 定稿。真車綠色路徑疊圖、實車控制、人工標註追蹤準確率
及手動按鍵驗收仍未驗證。Project 3 的控制程式維持 `simulation_only`。
[操作指南](../../projects/project3/README.md) · [驗收狀態](../../projects/project3/evidence/STATUS.md)
