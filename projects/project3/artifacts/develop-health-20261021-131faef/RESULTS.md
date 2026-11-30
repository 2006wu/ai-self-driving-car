# develop 整體環境與啟動檢查 — 2026-10-21

已切換 develop 並 git pull，版本 131faef，與 origin/develop 同步。未修改追蹤檔案、模型或既有成果；本次所有結果存放在新 artifacts 目錄。未重建或移除 volumes。

## 完整測試

執行 ./scripts/dev.sh test，exit 0。全部在 Docker 內執行。

| 範圍 | 結果 |
| --- | --- |
| Project 1 容器／核心資產／display health socket／VNC、noVNC 埠 | PASS |
| ModelB6 pip check + unittest | 93 tests, OK |
| Agent pip check + unittest + canonical export | 96 tests, OK；26 個匯出檔驗證 PASS |
| Project 3 pip check + unittest | 283 tests, OK |
| 合計 | 472 tests，0 skipped，0 failures，0 errors |

完整輸出：full-tests.log。

## 環境與主要功能

- Docker 28.0.4 / aarch64；compute、display 均 healthy。既有 5 個專案 images 都存在。
- OpenPilot / ModelB6 使用獨立 amd64 Python 3.8 環境；Project 3 的 Python 為 3.11.17；Agent 使用獨立 Python 3.11 image。未使用 host Python 虛擬環境。
- ModelB6 compatibility_check.py 與 step5.py preflight：PASS。檢查 teacher/model、資料、唯讀掛載、可寫 scratch、資源和埠；未啟動長時間訓練。詳 modelb6-compat.log、modelb6-preflight.log。
- Agent baseline_check.py、diagnosis_agent.py --offline：成功。容器未提供 GOOGLE_API_KEY，線上 Gemini 呼叫未執行，線上能力不列為 PASS。
- Project 3 p3 check：ONNX 模型成功載入；環境與模型資訊見 p3-environment.json。
- 既有 Docker integration smoke：PASS。greedy_iou / kalman_iou 各處理一張圖片、300 幀影片，檢查偵測一致、追蹤遺失／重新確認、最終 STOP。詳 integration.log、integration/summary.json。
- Qt/VNC 圖形啟動：60 幀影片成功完成並退出，詳 gui.log、gui-video/。此檢查未驗收所有鍵盤操作。
- OpenPilot ./scripts/openpilot.sh replay-jll-datac：讀取本地 dataC 路線，載入 TOYOTA PRIUS 2017 並進入 playing，觀察到速度及時間更新；按 q 正常退出（exit 0）。未重編譯、不更動既有 binary。未目視認證完整 OpenPilot 道路影像／UI。
- report3_figures：成功產生 report3/，包含 PID、tracker、BC ridge/MLP 訓練及閉環模擬、圖表與 summary.md。
- usa-verified、usa-sample、image-sample：validate --require-media --verify-pixels 全部 PASS。詳三份 quality JSON。
- body_interface replay-sim：mock、simulation_only=true、ok=90、rate_limited=10；replay-log：rate_limited=2、supervisor_stop=2。real transport 正確拒絕、exit 2。
- run2_acceptance --help：成功；轉換器與驗收工具的合併版測試納入 283 個 Project 3 測試。沒有實車 session 驗收。

## 真實 Mac webcam（與模擬分開）

Host capture-only ffmpeg helper 使用 --fps 15，Docker 消費端使用 --track --simulate-follow --max-frames 3000 --max-seconds 60。

實際處理 178 幀，latest-frame 取代 178 幀。向 ffmpeg 送出與 Ctrl-C 相同的 SIGINT 後，以 host 高解析度時鐘及 .01 s 輪詢觀察到 0.055402994155883789 s 內寫出 run-status.json。最終 STOP 在寫出該檔案之前完成。

消費端預期以 exit 2 / stream disconnected 結束，記錄 speed=0、turn=0、simulation_only=true、physical_control=false、cleanup_errors=[]，無自動重連。run-status 的 FAIL 表示刻意斷線，不是本次驗收失敗。詳 webcam/、webcam-latency.txt、webcam-consumer.log、webcam-helper.log。

## 結論與界線

本機 Docker 環境、完整離線測試及上述主要啟動流程均正常。真實 C2C/C3X／車體、Wi-Fi/SSH 裝置流程、致動器與實車安全尚未驗收；real transport 按設計停用。線上 API 缺少傳入的 key，未呼叫。未聲稱空白機器完整重建或長時間訓練已驗證。

檢查後保留原有 compute/display healthy 服務，停止本次建立的 replay、webcam helper 及消費端。Git 工作目錄乾淨。
