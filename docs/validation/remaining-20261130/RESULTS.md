# 其他功能驗證 — 2026-11-30

基準：`develop b501da9`，另保留本機既有 Ubuntu 修改。所有應用程式、測試與模型運算均在既有 Docker 環境執行；未修改應用程式、未重新訓練 ModelB6、未呼叫 Gemini API，未刪除或覆寫持久化資料。

| 範圍 | 實際結果 | 紀錄與限制 |
| --- | --- | --- |
| Project 3 完整測試 | 294 項、OK、零跳過 | [前一輪完整測試](../../../projects/project3/artifacts/report3-validation-20261130-02/tests.txt) |
| Project 3 VNC 影片顯示 | PASS，原始 YOLO 模型推論／追蹤並顯示 120 幀，正常完成 | [project3-display.txt](project3-display.txt)、[執行輸出](../../../projects/project3/artifacts/report3-validation-20261130-02/display-video/)。真實 Qt 視窗流程，非人工鍵盤驗收 |
| compute／display | 兩個容器 healthy | [project1.txt](project1.txt) |
| VNC 桌面 | PASS，健康 socket `ok=true`；Xvfb、openbox、launcher 存在；5900／6080 可連線 | [display.txt](display.txt)；主機 noVNC `/vnc.html` HTTP 200 |
| Project 1 完整 validate | 未通過，退出碼 1；`/data/dataB6` 不存在 | [project1.txt](project1.txt)；未降級成成功 |
| Project 1 replay／UI 資產 | 缺少已編譯 UI、JLL replay、官方備份 replay 與 dataC | [project1-assets.txt](project1-assets.txt)；不能進行道路播放 |
| Agent 離線測試 | Ran 96 tests in 1.792s；OK (skipped=7) | [agent.txt](agent.txt)；5 項缺教授 Agent 參考、2 項缺正式 export manifest |
| Agent canonical export verify | 未通過；正式 ModelB6 Step 6 manifests／來源輸出未還原 | [agent.txt](agent.txt)；整體 `test-agent` 退出碼 1 |
| Agent 離線診斷 CLI | 可執行，退出碼 0，`gemini_executed=false` | [agent-diagnosis.txt](agent-diagnosis.txt)；目前資料不足，結論正確為 UNKNOWN / NOT EVALUATED，不能視為已有內容的診斷 |
| ModelB6 依賴 | pip check PASS | [modelb6.txt](modelb6.txt) |
| TensorFlow CPU 與 Keras 存取 | PASS，TensorFlow 2.13.1；梯度 `[4,6]`；HDF5 存取前後輸出一致 | [tensorflow.txt](tensorflow.txt)；僅使用容器暫存檔與小型模型，不替代正式訓練驗收 |
| ModelB6 完整測試 | 未通過，7 個測試模組 import error，均缺 `datagenB6` | [modelb6.txt](modelb6.txt)；不是 7 個功能測試已執行 |
| ModelB6 compatibility check | 未通過；缺 teacher `saved_model/supercombo079.keras` | [modelb6-compatibility.txt](modelb6-compatibility.txt) |

Project 3 已能進行離線影像／影片推論與桌面顯示。Agent 的可獨立執行邏輯及 TensorFlow 基礎運算正常；Project 1 道路播放與 Project 2 完整流程仍需還原原始資料。

本次確認最新 develop 的提交僅補入 Project 3 的原始模型、參考與素材；Git 仍不包含 `external/aJLL/Agent/agent.py`、完整 `external/aJLL/ModelB6/`、dataB6 和先前 ModelB6 成果 volumes。恢復方式沿用 [Ubuntu 資料搬移說明](../../UBUNTU.md)，不要用空白或替代證據繞過驗證，也不要覆寫非空 volumes。

未驗證：Gemini 線上呼叫、人工按鍵、實體相機、真車／C2C、GPU 與 Project 1 道路播放；未進行正式報告 PDF／PPTX 製作或 commit／push。
