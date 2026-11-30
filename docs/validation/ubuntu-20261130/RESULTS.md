# Ubuntu develop 驗證 — 2026-11-30

基準：`develop` / `e5537c0`，另加本次未提交的 Ubuntu 相容性修改。
主機：Ubuntu 25.10 x86_64、Linux 6.17.0-41-generic、Docker Engine 29.7.2、
Compose v5.4.0。程式、套件安裝與測試均在 Docker 執行。

**結論：五個映像可在本機從零建置，桌面與 CPU 執行環境正常；完整既有進度驗收
仍待補回教授原始檔、模型、資料及 Mac Docker volumes。不能宣稱所有功能已通過。**
使用者已表示稍後補齊外部資料，因此保留完整資產檢查與其失敗結果。

## 實測結果

| 範圍 | 結果 | 依據／限制 |
| --- | --- | --- |
| compute／display／modelb6／agent／project3 映像 | BUILD PASS | 本機從零建立；不是完整 OpenPilot SCons build |
| compute／display 啟動 | PASS | 兩者 healthy；健康 socket 回覆 ok=true |
| noVNC 與 VNC | PASS | HTTP /vnc.html = 200；容器 5900／6080 可連線；主機只綁定 loopback 5910／6080 |
| Project 3 真實 Qt 視窗 | PASS | 合成圖片經 OpenCV imshow／waitKey／visible assert，在共享 X11 socket 的 display :99 顯示後清理；未使用真實模型 |
| compute／agent／project3／modelb6 pip check | PASS | No broken requirements found |
| Project 3 全測試 | OK，Ran 287，skipped=7 | [原始紀錄](project3-tests.txt)；含新增 Mac／Linux 相機後端回歸測試 |
| Agent 全離線測試 | OK，Ran 96，skipped=7 | [原始紀錄](agent-tests.txt)；不含 canonical export verify 成功 |
| TensorFlow CPU 與 Keras HDF5 | PASS | 梯度 [4,6] 與模型存取前後數值一致；[原始紀錄](tensorflow-smoke.txt) |
| ModelB6 完整測試 | BLOCKED／exit 1 | 7 個測試模組 import error：缺少 datagenB6；[原始紀錄](modelb6-tests.txt)。不是 7 個功能測試已執行 |
| Project 1 validate | BLOCKED／exit 1 | 容器檢查完成後停在 /data/dataB6 不存在 |
| Project 3 p3 check | BLOCKED／exit 2 | 缺少 external/aJLL/bodyjim/yolov5n_flat.onnx |
| Agent prepare_v2.py --verify | BLOCKED／exit 1 | 新建 modelb6-output volume 為空，沒有正式 step6 manifests／canonical 證據 |
| host.docker.internal | PASS（DNS only） | 解析為 172.17.0.1；不是主機串流端到端驗收 |
| Ubuntu 相機 override | CONFIG PASS | 基底與 override 合併通過 Compose config；本機無 /dev/video 裝置，未做實體擷取 |

Project 3 跳過項目包含 YoloPC.py 對照、ModelIntegrationTests 整個 class、
課程 uiview、真實圖片／影片推論、GUI 與 benchmark。`setUpClass` 跳過會省略整個
class，不能由 Ran 數字直接推算原本所有測試的覆蓋率。Agent 跳過 5 個教授
agent.py 對照測試與 2 個既有匯出證據的 report 測試。
既有 Mac 文件的 293 是不同資產狀態；本次新增 1 個回歸測試，沒有刪除舊測試。

## 環境狀態

OpenPilot checkout 固定 `d891d3df476cdaca52dc350bcfdaaa137bbc3840`，
Python 3.8.10、Poetry 1.3.2、SCons 4.4.0。新建原始碼 volume 尚無
`selfdrive/ui/_ui`；本次未執行全量 SCons，需還原既有成果或另行完整編譯。
Project 3 使用 Python 3.11.18、numpy 1.26.4、onnx 1.17.0、
onnxruntime 1.20.1、opencv-python 4.10.0.84，CPUExecutionProvider 可用。
ModelB6 使用 TensorFlow CPU 2.13.1。NVIDIA 驅動未正常運作，本次未啟用 GPU。
TensorFlow wheel 大小與 SHA-256 通過原下載工具的固定值校驗。

compute／display 保留啟動，供本機 noVNC 使用。建立了專案 named volumes，
其中 openpilot-repo 為新官方 source，其餘資料／輸出 volumes 尚未還原 Mac 資料；
沒有刪除既有 volumes、資料或修改其他專案容器。Agent／Project 3 的空 artifacts
掛載目錄由 Docker 建立。原始測試未被改成忽略缺資料或自動產生替代證據。

## 待補資料後驗收

依 [Ubuntu 文件](../../UBUNTU.md) 的清單補回 external／artifacts 與持久化
volumes，再執行 `./scripts/dev.sh test`、ModelB6 compatibility_check、
`p3 check`、圖片／影片／noVNC 推論及原本 Replay 目視驗收。
補資料前不要重跑訓練來替代原始成果，也不要將封存檔解壓覆蓋非空且正在使用的 volume。

未驗證：完整 OpenPilot 編譯、教授模型推論／訓練成果重現、Replay 道路畫面、
實體相機與鍵盤互動、即時主機串流、Gemini 線上 API、GPU、Run2 實車或 C2C。
Mac 的相機分支透過 mock 回歸驗證，未在實體 Mac 重跑。
所有控制仍為 simulation_only。提交與推送未執行。
