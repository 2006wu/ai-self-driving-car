# Ubuntu 執行方式

沿用 `docker/` 中的五個服務與 `scripts/dev.sh`，不需要另外安裝主機 Python、
CUDA 或桌面 Qt。Ubuntu x86_64 原生執行 amd64 容器；Apple Silicon 仍由
Docker Desktop 模擬 OpenPilot／ModelB6。Agent／Project 3 使用主機原生架構。
本次實測主機為 Ubuntu 25.10 x86_64；其他 Ubuntu 版本尚未實測。

## 首次啟動

在專案根目錄確認 Docker Engine 已啟動，且目前帳號有使用權限：

```bash
docker info
docker compose version
docker compose -f docker/docker-compose.yaml --profile all config --quiet
./scripts/dev.sh build
./scripts/dev.sh up
./scripts/dev.sh status
```

若 Docker socket 出現 permission denied，請由管理員設定 Docker 使用權限，
或以 `sudo ./scripts/dev.sh ...` 執行。Docker 容器目前以 root 寫入 artifacts；
若需要從主機編輯新產物，只針對產物目錄調整擁有者，不要對整個專案遞迴 chmod。
不要為了執行這個專案變更 NVIDIA 驅動；預設使用 CPU。

瀏覽器開啟 <http://localhost:6080/vnc.html>，密碼 `0000`。
Ubuntu Wayland／X11 均透過 noVNC 使用容器桌面，不需要 `xhost +`。
服務 healthy 只表示容器桌面與健康 socket 正常，不代表 OpenPilot 已編譯或道路播放成功。

只有 Git 原始碼時，可先單獨建置、測試 Project 3 與 Agent：

```bash
./scripts/dev.sh build project3 agent
./scripts/dev.sh test-p3
# 單跑 Agent 測試；完整 test-agent 還會查驗原本的 ModelB6 匯出證據。
docker compose -f docker/docker-compose.yaml --profile project2 run --rm --no-deps agent \
  sh -ec 'python -m pip check; python -m unittest discover -p "*_tests.py" -v'
```

缺少外部檔案時部分測試會 SKIP；這不等於完整驗收通過。
本次實測與限制見 [Ubuntu 驗證紀錄](validation/ubuntu-20261130/RESULTS.md)。

## 從 Mac 補齊既有進度

`develop b501da9` 起已包含 Project 3 的 `bodyjim/` 模型與程式、UI 參考、
`bus.jpg`、`inputs/usa.hevc` 及課程 `reference/uiview.py`，先更新 develop。
更新後本機 Project 3 完整測試為 294 項、零跳過，圖片／影片與 VNC 顯示均通過，
見 [最新驗證](validation/report3-20261130.md)。以下其他資產仍須視本機狀態補回；
保留原檔與雜湊，不要拿替代模型當作原成果：

| 位置 | 用途 |
| --- | --- |
| `external/aJLL/`（包含 `ModelB6/`、`Agent/agent.py`、`bodyjim/yolov5n_flat.onnx`、`bodyjim/YoloPC.py`） | 教授模型、原始程式與基準對照 |
| `projects/project3/artifacts/`（包含 `bus.jpg`、`inputs/`、`reference/uiview.py`） | 推論圖片、影片與課程參考 |
| `projects/project2/agent/artifacts/` | canonical 匯出、影像與過去 Agent 紀錄 |
| `external/installop-assets/` | 原始下載檔與還原依據 |
| Docker volume `ai-self-driving-car_openpilot-repo` | 已編譯 UI／replay、tools092、JLL 相容版與 dataC |
| Docker volume `ai-self-driving-car_replay-data` | dataB6 與原有 replay 資料 |
| Docker volumes `ai-self-driving-car_modelb6-derived`、`ai-self-driving-car_modelb6-output` | 衍生訓練資料、checkpoint 與正式輸出證據 |

Mac 的 named volumes 在 Docker Desktop VM 內，複製 Git 資料夾不會帶過來。
先停止此專案容器再備份，勿刪除 volumes。`op-runtime`、`op-socket` 含暫存
socket，不要從另一台主機搬移，讓服務自行重建。原始碼 volume 為 Linux amd64，
可在 x86_64 Ubuntu 使用；Mac 原生 `.venv`／CoreML 不搬入 Linux 執行環境。

備份與還原可用 Docker volume 的 tar 匯出／匯入流程。還原前先在 Ubuntu
停止此專案容器，核對備份 checksum，並保留本機既有 volume 的備份。
**不要把封存檔直接解壓覆蓋正在使用或非空的 volume**；這會混合兩份成果。
若已啟動過本機 compute，新的 `openpilot-repo` 只含官方 source，仍需另行
安全還原舊成果。只重新 build image 不會更新既有 volume。

補齊之後執行：

```bash
./scripts/dev.sh up
./scripts/dev.sh test
./scripts/dev.sh p3 check
./scripts/dev.sh modelb6 /workspace/student/compatibility_check.py
./scripts/dev.sh agent diagnosis_agent.py --offline
./scripts/dev.sh p3 run artifacts/bus.jpg --track --output artifacts/ubuntu-image-001
./scripts/dev.sh p3 run artifacts/inputs/usa.hevc --track --simulate-follow \
  --max-frames 300 --output artifacts/ubuntu-video-001
./scripts/dev.sh p3-display run artifacts/inputs/usa.hevc --track --display \
  --max-frames 300 --output artifacts/ubuntu-display-001
```

每次使用新的輸出目錄。Project 1 Replay 目視驗收沿用根 README 的指令。
`./scripts/dev.sh test` 保留完整資產查驗，缺資料時會失敗，不會降級成通過。
Agent live 仍需 `GOOGLE_API_KEY`，不屬於本次離線驗證。

## Ubuntu 相機

`Frames` 在 macOS 保留 AVFoundation，Linux 使用 OpenCV 原生後端
（一般 USB 相機為 V4L2）。容器預設不取得相機；需要時才明確套用 override：

```bash
ls -l /dev/video*
# 預設把主機 /dev/video0 映射為容器相機 0。
# 需要其他裝置時先 export P3_CAMERA_DEVICE=/dev/video2。
docker compose -f docker/docker-compose.yaml \
  -f docker/docker-compose.ubuntu-camera.yaml --profile project3 \
  run --rm --no-deps project3 python -m p3.cli run 0 --camera \
  --track --max-frames 300 --max-seconds 30 --output artifacts/ubuntu-camera-001
```

相機不存在時 Docker 會明確失敗；不使用 privileged 模式。
此處為 headless 錄製，結果可從 artifacts 檢視。實體相機、鍵盤操作及車輛
仍需現場驗收。所有 follow／PID／學習控制維持 simulation_only，未啟用實車控制。

## 主機串流

Linux 的 `host.docker.internal` 已由 Compose 指向 host-gateway。
Docker Engine 的 gateway 不能存取只監聽主機 `127.0.0.1` 的串流服務；
請讓你自己的串流服務監聽 Docker bridge 可達的主機位址，或使用可達的 LAN URL：

```bash
./scripts/dev.sh p3-stream http://YOUR_HOST_IP:8081/ --track \
  --max-frames 300 --max-seconds 30 --output artifacts/ubuntu-stream-001
```

依你的網路限制來源存取。`tools/mac-webcam-stream.sh` 是 Mac AVFoundation helper，
不適用 Ubuntu；Ubuntu 可直接採用上方 V4L2 裝置映射。
