# Stream fix verification — 2026-10-21

Branch: codex/project3-camera-stream.
Pulled origin first, then merged origin/develop (f22ca40) with merge commit f7d61db. No conflicts.

## Docker software tests

- Before modifications: ./scripts/dev.sh test-p3 — 189 tests, OK (before.log).
- After modifications: ./scripts/dev.sh test-p3 — 192 tests, OK (after.log).
- Deterministic fake capture coverage: latest-only replacement, 100-frame backlog drained independently of consumer, stale pending frame rejection, disconnect superseding pending data, no frame reuse, daemon worker cleanup/release and buffer-size request.
- Helper argument coverage: default/15/30 output fps always captures at 30; -r appears after -i. Executable stubs run in Docker; no camera in unit tests.

## Real Mac camera acceptance (separate from synthetic tests)

Host helper: ./projects/project3/tools/mac-webcam-stream.sh --fps 15
Consumer: ./scripts/dev.sh p3-stream http://host.docker.internal:8081/ --track --simulate-follow --max-frames 3000 --max-seconds 60 --output artifacts/stream-fix-20261021/hardware-disconnect

Camera opened successfully with capture framerate 30 and output -r 15.
During active capture, sent SIGINT directly to the ffmpeg helper process (same signal as terminal Ctrl-C). A host high-resolution clock measured 0.04150390625 seconds from signal delivery to observation of run-status.json (poll interval .01 s). STOP is emitted before that file is written. The file was absent before this fresh run; no overwrite occurred.

Consumer processed 324 frames; stream_dropped_frames/application_skipped_frames=131. It exited 2 with 'stream disconnected', did not reconnect, and recorded zero cleanup errors. Final simulated_control: state STOP, action STOP, speed 0, turn 0. Both helper and consumer exited. See hardware-disconnect/events.jsonl, run-status.json, and hardware-stop-latency.txt.

Acceptance: PASS for this camera's lower output rate and prompt source-interrupt STOP. Local simulation only; no physical control. Sensor timestamps/drops and physical following remain untested. The local acquisition deadline cannot certify upstream sensor freshness or interrupt long model inference.
