# 文件導覽

先查看根目錄 [README](../README.md) 的使用方式，以及
[三份定稿、實測證據與封存索引](../reports/README.md)。狀態以各文件頂端的日期為準；
較早的實驗紀錄保留當時結果，不代表目前工作目錄仍含所有歷史檔案。

| 主題 | 文件 | 用途 |
| --- | --- | --- |
| 統一 Docker 操作 | [DOCKER](DOCKER.md) | 三個 Project 的建立、測試、執行與資料掛載 |
| Project 1 BUILD | [IMPLEMENTATION](IMPLEMENTATION.md) | Docker、UI、replay 的實作與修正 |
| Project 1 驗證 | [INSTALLOP_AUDIT](INSTALLOP_AUDIT.md) | 實測、驗證範圍與清理分類 |
| 原始流程參考 | [JLL 安裝與 Replay 歷史流程](reference/JLL_INSTALL_REPLAY.md) | 原始 Ubuntu 安裝、舊版排錯與 2026-10-04 快照；非目前操作手冊 |
| 本機資產 | [INSTALLOP_ASSETS](INSTALLOP_ASSETS.md) | 原始下載來源、hash 與保存位置 |
| 課程範圍 | [COURSE_PLAN](COURSE_PLAN.md) | 教授要求的專案摘要 |
| Project 3 ACT | [PROJECT3](PROJECT3.md) | Run1–2 稽核、追蹤／控制離線工具與硬體驗收連結 |
| Project 3 成果與原始證據 | [狀態](../projects/project3/evidence/STATUS.md) · [產物索引](../projects/project3/artifacts/README.md) | Run1 檔案推論、Run2 Comma 隔離台架及歷史測試 |
| 跨平台驗證 | [Mac 整體健檢](../projects/project3/artifacts/develop-health-20261021-131faef/RESULTS.md) · [Ubuntu 驗證](validation/remaining-20261130/RESULTS.md) | 對照實際完成項目與搬機資料缺口 |
| Project 2 THINK | [PROJECT2](PROJECT2.md) | 課程要求、架構、目前狀態與歷史規劃 |
| Project 2 驗證 | [PROJECT2_AUDIT](PROJECT2_AUDIT.md) | 依日期累積的調查與驗收證據 |
| 實驗日誌 | [EXPERIMENT_LOG](EXPERIMENT_LOG.md) | 實驗、決策與結果的歷史紀錄 |
| ModelB6 操作 | [ModelB6 README](../projects/project2/modelb6/README.md) | 隔離環境、Steps 5–10 命令 |
| Agent 操作 | [Agent README](../projects/project2/agent/README.md) | 目前 baseline／v2 檔案與離線命令 |
| Do New v2 | [DO_NEW_V2](../projects/project2/agent/DO_NEW_V2.md) | Diagnosis、Vision、Unified 與證據工具 |
| Framework review | [FRAMEWORK_REVIEW](../projects/project2/agent/FRAMEWORK_REVIEW.md) | 5-Level 架構分析與歷史 v1 定位 |

## 目前狀態

- Project 1：已有 USA／Taiwan replay 畫面與環境技術驗證；全新空 volume
  的端到端重建仍不是已完成成果。
- Project 2：原始課程範圍完成；模型調查及短訓練修復候選的結果已記錄。
  技術驗證不等於駕駛品質通過。
- Agent：baseline、Evidence v1 歷史 live、USA/final Vision 單張 live 已驗收。
  Diagnosis／Unified 的指定工具實測已完成；2026-10-16 已核對這兩次回答並另存來源／措辭修正，
  詳見 [內容核對](../reports/evidence/project2/Agent-Content-Review-20261016.md)。未驗證跨樣本可靠度。
- Evidence v1 source 可由 Git `e1a1bc5` 追溯；目前工作目錄保留 baseline／v2。
  清理時 44 個測試與歷史 55 個測試的差異來自移除 11 個 v1-only tests；
  新增 CLI、Unified trace／prompt 與 report context 測試後，目前為 96/96；推送前再次通過。見 Project 2 audit §34–48。
- Project 3 ACT：YOLO、kalman_iou／benchmark、MOT/CVAT 匯入與三追蹤器評估、
  latest-frame webcam/stream、PID 模擬、control dataset、ridge/MLP BC、1.0 m
  too-close stop、mock/dry-run body interface、Run2 匯出／量測 checklist 及 Report 3
  圖表工具已完成。Mac Docker 293 項（`develop` 31f5527），Ubuntu Docker 294 項
  （`develop` 95d3cdd），兩次都零跳過。Mac `develop` 131faef 全機健檢
  為 472 tests（當時 P3 283），stream SIGINT 後軟體 STOP 約 0.05 s。
  Report3 已定稿。Run2 的 Wi-Fi／SSH、相機、UI 和模型預測路徑已在隔離 Comma
  台架驗證。真車綠色路徑疊圖、實車控制、真人 CVAT 標註評估及 `--display`
  的 q/c/n/r/s 手動測試仍未驗證。追蹤對象連續性需人工 `target_identity`；
  所有控制維持 `simulation_only`。[Project 3](PROJECT3.md)

## 版本控制與本機內容

Git 保存學生程式、文件、Report1–3 交付檔及部分課程參考與 Project 3 實驗證據。
Comma 原始量測、歷史簡報封存，以及未納入 Git 的講師資料、模型、
canonical exports 和 Docker volumes 隨本機工作區保存。搬機時核對
[交付檔與封存](../reports/README.md)及[資產還原清單](UBUNTU.md#從-mac-補齊既有進度)。

[原始 README 對照與歷史驗證](reference/ORIGINAL_README_COMPARISON.md)

## 快速瀏覽程式與文件

若只需要閱讀程式和文件，可以用部分複製與 sparse checkout，按需要下載實驗產物：

```bash
git clone --filter=blob:none --sparse https://github.com/2006wu/ai-self-driving-car.git
cd ai-self-driving-car
git sparse-checkout set docker docs scripts projects/project2
```

需要 Project 3 的完整資料、報告及重現輸入時，執行 `git sparse-checkout disable`，再依對應的操作指南執行。
