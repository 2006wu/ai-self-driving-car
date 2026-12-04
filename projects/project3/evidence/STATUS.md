# Project 3 verification status — 2026-12-05

Recorded suites: **293 tests, zero skipped** (Mac Docker, `develop` 31f5527)
and [**294 tests, zero skipped**](../artifacts/report3-smoke-20261201/tests.txt)
(Ubuntu Docker, `develop` 95d3cdd). [Report3 and its evidence](../../../reports/README.md)
include the Comma bench, live-camera capture and model-path results.

## Earlier validation

Box venv docs check: **286 tests, OK (skipped=7)**. That check used the user-authorized existing `/workspace/scratch/venv-p3/bin/python`
from `projects/project3`; Docker is unavailable on this box. No new Docker or
hardware execution is claimed. Supported reproduction remains `./scripts/dev.sh`.

The user-reported Mac `develop` **131faef** full local health check passed
**472 tests across projects**, including **283 Project 3 tests at that revision**.
Mac webcam/network stream software STOP was about **0.05 s after SIGINT**.
Those observations are revision-specific and do not establish actuator latency.
Historical [107-test validation](validation-20261016/REPORT.md) and
[163-test Docker validation](docker-20261021/RESULTS.md) retain their original scope.

| Component | Current software status | Evidence / limit |
|---|---|---|
| Run1 YOLO image/video, geometry, EOF and file benchmark | Implemented; software verified | Existing model/file evidence and tests; no labeled detection accuracy claim |
| Tracking/overlay and target selection | Implemented; software verified | Greedy IoU production default; manual display keys still pending |
| `kalman_iou` and tracker benchmark | Implemented; synthetic verified | `tests/test_motion_tracking.py`; synthetic crossings/motion/occlusion/jitter/dropout, no real identity claim |
| MOT/CVAT import and `evaluate --trackers all` | Implemented; offline verified | `tests/test_mot_import.py`; compares greedy_iou/hungarian/kalman_iou; real reviewed annotations pending |
| Webcam/network `stream:` latest-frame reader | Implemented; automated tests and Mac smoke | `tests/test_stream.py`; Mac STOP ~0.05 s after SIGINT; full manual acceptance pending |
| PID follow and `pid_sim` | Implemented; simulation verified | `tests/test_pid_follow.py`; authored kinematic scenarios, no physical dynamics validation |
| `p3_control_dataset/1.0` | Implemented; offline verified | `tests/test_control_dataset.py`; synthetic teacher data and recorded software labels |
| Ridge/MLP behaviour cloning | Implemented; simulation/offline verified | `tests/test_bc_baseline.py`; no real driving or stability guarantee |
| Too-close hard stop | Implemented; software verified | SafetySupervisor, width-based 1.0 m threshold, zero forward speed/no reverse; `tests/test_too_close_stop.py`; cannot guarantee clearance from an approaching person |
| Body interface | Implemented; mock/dry-run verified | `tests/test_body_interface.py`; watchdog, e-stop latch, rate/acceleration limits; `simulation_only=True`; real transport refused |
| Run2 session export and acceptance checker | Implemented; software verified | `tests/test_real_session.py`, `tests/test_run2_acceptance.py`; log PASS is not hardware acceptance |
| Run2 pipeline measurements | Implemented; software verified | `tests/test_run2_logging.py`; frame age, too_close gate/safety_stop, operator_stop and replacement counters |
| Report 3 figures | Implemented; synthetic/offline verified | `tests/test_report3_figures.py`; CSV/Markdown/PNG, missing evidence stays explicit |
| Real tracking accuracy | NOT TESTED | Human CVAT annotation/review and real multi-person evaluation pending |
| Run2 target identity continuity | NOT_MEASURED without annotation | Requires reviewed `target_identity` per selected frame; tracker IDs cannot establish person identity |
| Run2 isolated Comma Wi-Fi/SSH, camera, UI and model | VERIFIED ON BENCH | [Bench measurements](../artifacts/run2-comma-20261204/attempt-04/measurements.json) and [path summary](../artifacts/run2-comma-20261204/attempt-07-path/path-summary.json) |
| Run2 on-road green overlay and vehicle response | NOT VERIFIED | Externally powered bench isolated from vehicle and actuators. See [hardware checklist](../HARDWARE.md) |
| Physical C2C/comma body control | NOT IMPLEMENTED by design | Separate safety review required; no real transport |

New pipeline logs automatically supply acquisition/decision frame age, `too_close`,
`safety_stop` episode onsets, operator-stop onsets and cumulative latest-frame
replacement counters. Stop latency remains NOT_MEASURED when no operator stop
was requested. Missing older fields can use the documented measurement sidecar.
Zero too-close events can pass coverage only; they do not demonstrate a triggered
stop. Replacement counters are not sensor/network packet loss measurements.

Open validation areas include the on-road overlay and vehicle response,
human-reviewed CVAT tracking accuracy and manual `q/c/n/r/s` with `--display`.
Control outputs in the project remain simulation-only.

See the [ordered guide](../README.md), [verified commands](COMMANDS.md) and
[requirements audit](../../../docs/PROJECT3.md).
