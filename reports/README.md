# AI 自駕車專案總覽

Project 1 建立可編譯、重播和顯示的 OpenPilot 環境。Project 2 用道路資料訓練並驗證 ModelB6，再用 Agent 查證實驗證據。Project 3 完成電腦端 YOLO 偵測，以及隔離台架上的 Comma 即時相機、模型與裝置畫面展示。

## 簡報定稿

| 專案 | 可編輯 PPTX | PDF | 頁數 |
| --- | --- | --- | ---: |
| Project 1 BUILD | [2609巫承志Report1.pptx](2609巫承志Report1.pptx) | [Report1 PDF](2609巫承志Report1.pdf) | 26 |
| Project 2 THINK | [2609巫承志Report2.pptx](2609巫承志Report2.pptx) | [Report2 PDF](2609巫承志Report2.pdf) | 38 |
| Project 3 ACT | [2609巫承志Report3.pptx](2609巫承志Report3.pptx)（本機） | [Report3 PDF](2609巫承志Report3.pdf)（本機） | 27 |

Report1 採用修訂第 12、18、22 頁的版本，Report2 採用確認配色的桌面 v9，Report3 以 2026-12-05 確認的 Run1–Run2 版為基礎，在 Run2 增補 2026-12-06 的 Comma 端 YOLO 與道路影片台架實測。Report3 的 PPTX／PDF 和 [Comma 原始量測](../projects/project3/artifacts/run2-comma-20261204/)留在本機，搬移工作區時要一併帶走。原精修版路徑已連到 `reports/` 的定稿。六份交付檔的頁數、大小及 SHA-256 都在[封裝清單](manifest.json)。

## Project 1 BUILD｜讓 OpenPilot 能重播及顯示

在 Apple Silicon Mac 的 Docker Desktop 執行 `linux/amd64` OpenPilot v0.9.1，將編譯與 replay 放在 `compute`，將 Qt、Xvfb、VNC/noVNC 放在 `display`。兩個容器共享訊息佇列與 VisionIPC 所需的 IPC 和 socket 路徑。資料、原始碼和編譯成果保存在 Docker volumes。[實作紀錄](../docs/IMPLEMENTATION.md)

最難排查的是原始 `replayJLL` 已進入 `playing`，UI 卻因 msgq header 大小不同而退出。比對出兩端的 456 和 312 bytes 後，在隔離 volume 重新編譯 `replayJLL.compat`，保留講師原始 binary。Mac 後續在 VNC 目視確認 Taiwan 夜間道路與車速，以及 USA 道路、車道疊圖和車速。[InstallOP 稽核與播放紀錄](../docs/INSTALLOP_AUDIT.md)

## Project 2 THINK｜訓練、驗證和追查模型結果

- **ModelB6 Step 5**　在 Python 3.8 容器找回並掛載講師參考檔，將產生的 teacher labels 和模型權重寫入獨立的輸出 volume。檢查相鄰影格、資料切分與循環狀態重設後，用 CPU 跑完 60 epochs，保留 epoch 25 的最佳驗證 checkpoint 和 epoch 60 的最終權重。[訓練紀錄](../docs/EXPERIMENT_LOG.md#p25--full-labels-and-60-epoch-step-5-run-2026-10-05)
- **ModelB6 Step 6**　用相同前處理比較 best／final 在 USA、Taiwan 全段影片的輸出。Best 的路徑較平滑，但兩段不同畫面的輸出高度相似。後續以輸入擾動、encoder 分層與梯度對照追查低影像敏感性，保留駕駛品質和跨地區泛化為未驗證。[模型與受控實驗稽核](../docs/PROJECT2_AUDIT.md)
- **AI Agent**　以獨立 Python 3.11 容器執行 Baseline 和後續證據診斷工具。Gemini 模型版本與配額曾影響線上展示，離線查證和線上報告分開記錄。Baseline 完成線上工具呼叫與回答，後續也取得指定的 Vision、Diagnosis 和 Unified 實測紀錄。[Agent 使用方式](../projects/project2/agent/README.md) · [報告內容核對](evidence/project2/Agent-Content-Review-20261016.md)

## Project 3 ACT｜Run1 電腦端偵測、Run2 裝置端展示

- **Run1**　保留課程 YOLOv5n flat ONNX 模型，使用 ONNX Runtime CPU，按課程前處理與座標映射呈現偵測結果。Ubuntu Docker 實測的圖片偵測到 4 人，錄製道路片段處理 120 幀且應用程式跳幀為 0。同一張圖片暖機後取樣 8 次，推論中位數 32.01 ms、P95 34.92 ms。[圖片狀態](../projects/project3/artifacts/run2-comma-20261204/run1-image-status.json) · [影片狀態](../projects/project3/artifacts/run2-comma-20261204/run1-video-status.json) · [效能原始數據](../projects/project3/artifacts/run2-comma-20261204/run1-benchmark.json)
- **Run2**　Comma 使用外部電源並與車輛及馬達控制線分離。現有 sunnypilot 的程序路徑與課程腳本不同，因此使用裝置原生環境，在獨立的參數與訊息空間執行相機、校正、模型和 UI。測試狀態由台架提供，相機影像和模型推論來自實體裝置。重拍定稿畫面的一輪收到 254 筆 `roadCameraState`、214 筆 `modelV2` 更新。[相機、模型與 UI 的重拍量測](../projects/project3/artifacts/run2-comma-20261204/reshoot-03-20261204/measurements.json)
- **路徑補測**　待機節電時，模型與相機程序所需核心未上線。利用韌體的電源模式切換完成量測後，恢復原本節電狀態，裝置回到平常介面。共取得 168 個獨立影格的模型路徑，每筆包含 33 個預測點，涵蓋 10 秒。台架未進入上路接管狀態，真車綠色路徑疊圖與實際車輛反應仍未驗證。[路徑統計](../projects/project3/artifacts/run2-comma-20261204/attempt-07-path/path-summary.json) · [路徑原始數據](../projects/project3/artifacts/run2-comma-20261204/attempt-07-path/last-model-path.csv)
- **12 月 6 日 Run2 台架加測**　在 Comma 上用原 YOLOv5n ONNX 模型跑 CPU 推論，測試圖辨識到 4 人，也在即時相機畫面上標出多類別物件。用 Comma 鏡頭拍攝 Mac 播放的道路影片時，6 張畫面都與相同 frame ID 的原生模型路徑配對。每條預測含 33 點，涵蓋 10 秒。這組實驗驗證兩種輸出能在同一影格取得，實車路徑準確度仍未驗證。截圖與原始數據保存在本機。
- **延伸工程**　追蹤、模擬跟隨、過近停止、PID／行為複製、資料匯出和 mock transport 另有軟體端紀錄，採合成場景或錄製素材，實車控制未驗收。[Ubuntu 軟體短測](../projects/project3/artifacts/report3-smoke-20261201/smoke.txt) · [合成驗收資料](../projects/project3/artifacts/report3-smoke-20261201/synthetic-acceptance.json)

## 我在 Mac 與 Ubuntu 的實測

| 環境 | 實際確認的範圍 | 紀錄 |
| --- | --- | --- |
| Apple Silicon Mac・Docker | Project 1 重播與顯示有目視紀錄。整體檢查中 ModelB6 93 項、Agent 96 項、26 份正式匯出檔通過。後續 Project 3 共 293 項測試全過，另有實體 Mac webcam 擷取與模擬停止測試紀錄。 | [整體環境與 webcam 紀錄](../projects/project3/artifacts/develop-health-20261021-131faef/RESULTS.md) · [Project 3 測試狀態](../projects/project3/evidence/STATUS.md) |
| Ubuntu 25.10 x86_64・Docker | 五個映像建置成功。Project 1 雙容器與 noVNC 正常，缺少原始資產與已編譯檔，當輪未完成道路重播。Project 2 的 TensorFlow CPU、Keras 存取、Agent 離線 CLI 成功，Agent 96 項測試有 7 項跳過，完整 ModelB6 與正式匯出驗證待還原資料。Project 3 補齊模型後通過 294 項測試、零跳過，並完成 Run1 圖片、影片與 Qt 顯示。 | [建置與環境](../docs/validation/ubuntu-20261130/RESULTS.md) · [補驗與資料缺口](../docs/validation/remaining-20261130/RESULTS.md) · [Project 3 測試原始輸出](../projects/project3/artifacts/report3-smoke-20261201/tests.txt) |
| Comma・原生 sunnypilot | Run2 台架的即時相機、模型、預測路徑和裝置畫面均有證據。韌體及正常介面在測試後恢復原有運作。 | [台架主量測](../projects/project3/artifacts/run2-comma-20261204/attempt-04/measurements.json) · [重拍量測](../projects/project3/artifacts/run2-comma-20261204/reshoot-03-20261204/measurements.json) |

日常從根目錄操作。Project 1 的重播與顯示入口是 `./scripts/openpilot.sh`，Project 2 和 Project 3 使用 `./scripts/dev.sh`。OpenPilot／ModelB6 與 Agent／Project 3 的 Python 3.8／3.11 執行環境各自隔離。搬機時按清單還原資料、模型與輸出 volumes。[Docker 使用方式](../docs/DOCKER.md) · [Ubuntu 資料搬移說明](../docs/UBUNTU.md)

## 歷史版本與佐證

- [Report2 配色與版面 QA](evidence/project2/Project2-Visual-Refinement.md) · [Report2 逐頁修訂紀錄](evidence/project2/Professor-Review-Refinement.md)
- AI 控制研究紀錄保存在原目錄。[Readiness](ai-control-readiness-20261020/REPORT.md) · [Milestone 2](ai-control-milestone2-20261020/REPORT.md) · [Milestone 3](ai-control-milestone3-20261020/REPORT.md)
- 2026-12-05 的本機封存收錄 Report3 舊版、產生簡報用的腳本、圖表資料和預覽。清單記下原始位置、封存位置與檔案指紋。[搬移與校驗清單](.archive/20261205-project-closeout/archive-manifest.json)
- 2026-10-16 的歷史封裝紀錄列出 `reports/.archive/20261016-merged-reports/`，內含舊版、建置檔、`before-inventory.json` 與 `cleanup-receipt.json`。該封存排除 Git 追蹤，目前工作目錄沒有這份封存。更早的歷史紀錄提到 `Documents/Project2-Archive`。[封裝清單](manifest.json)
