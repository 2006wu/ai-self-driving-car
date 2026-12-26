# Project 3 artifact index

| Evidence | Location | Scope |
| --- | --- | --- |
| 2026-12-04 Comma bench | [Main measurements](run2-comma-20261204/attempt-04/measurements.json) · [Model path](run2-comma-20261204/attempt-07-path/path-summary.json) · [Final reshoot](run2-comma-20261204/reshoot-03-20261204/measurements.json) | Local hardware evidence from the externally powered, isolated bench. The test directories retain raw captures, unsuccessful attempts and cleanup logs. |
| 2026-12-01 Ubuntu | [Run1 and software smoke](report3-smoke-20261201/) · [294 tests](report3-smoke-20261201/tests.txt) | Real recorded-road input, image inference and software-only tracking and control checks. |
| 2026-11-30 Ubuntu | [Synthetic and offline validation](report3-validation-20261130-01/) · [Follow-up validation](report3-validation-20261130-02/) | Controller simulations, dataset export, and recorded-video UI and tracking checks. |
| 2026-10-21 Mac | [Full workspace health check](develop-health-20261021-131faef/RESULTS.md) | Docker health, original replay data, Project 2 checks and physical Mac webcam with simulated STOP. |
| Course reference and input | [Reference script](reference/uiview.py) · [Recorded inputs](inputs/) · [Sample image](bus.jpg) | Reproduction inputs and source references stored at their original paths. |

The approved PPTX and PDF are indexed in [reports](../../../reports/README.md).
The original PPTX path in the bench output links to the approved file. Local
presentation drafts and build files moved to the [closeout archive](../../../reports/.archive/20261205-project-closeout/archive-manifest.json).

## 歷史輸出影片

以下四段無聲疊圖共 278.6 MB，存放在 [Project 3 歷史驗證影片 Release](https://github.com/2006wu/ai-self-driving-car/releases/tag/p3-historical-overlays-20261226)。這些是既有產出。原始輸入、量測、預覽和報告仍在工作區中。

| 原始目錄 | 影片 |
| --- | --- |
| [validation-20261016/stability-video](validation-20261016/stability-video/) | [下載 AVI](https://github.com/2006wu/ai-self-driving-car/releases/download/p3-historical-overlays-20261226/validation-20261016-stability-video-overlay.avi) |
| [validation-20261016/stability-video-final](validation-20261016/stability-video-final/) | [下載 AVI](https://github.com/2006wu/ai-self-driving-car/releases/download/p3-historical-overlays-20261226/validation-20261016-stability-video-final-overlay.avi) |
| [native-gui](native-gui/) | [下載 AVI](https://github.com/2006wu/ai-self-driving-car/releases/download/p3-historical-overlays-20261226/native-gui-overlay.avi) |
| [full-video](full-video/) | [下載 AVI](https://github.com/2006wu/ai-self-driving-car/releases/download/p3-historical-overlays-20261226/full-video-overlay.avi) |

[清單](historical-overlays.json)可核對檔案大小、SHA-256 和[來源提交](https://github.com/2006wu/ai-self-driving-car/commit/89e6b3e9f9043053057bd7e31e0d9a637bc98916)。復原舊的檔案布局時，依清單將附件放回對應路徑。

## Historical snapshots

Existing local evidence was added to git on 2026-11-30 without rerunning experiments.
Run metadata, logs and acceptance notes retain their original dates and outcomes.

- `report3-draft-001`, `report3-draft-002` and the `report3` directory under
  `develop-health-20261021-131faef` contain draft figures and synthetic simulation results.
- Image/video inference, tracking and controller outputs are offline or local
  software simulation. Camera capture and stream checks do not establish physical
  braking or actuator acceptance; failed and partial checks remain evidence.
- `inputs`, `bus.jpg`, `reference` and the tracked `external/aJLL/bodyjim` files
  preserve the existing inputs, reference code and original ONNX model.

These are historical snapshots, not a claim that all runs passed or that their
results describe the current revision. Use a fresh artifacts directory for new
results. Environments, caches and extracted course documents remain local.
