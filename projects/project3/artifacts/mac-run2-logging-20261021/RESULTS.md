# Run2 logging / docs Mac verification — 2026-10-21

## Branch tests

- codex/project3-run2-logging, 33e9890: 293 tests in 13.632s, OK, no skips.
- codex/project3-docs-sync, 8477060: 293 tests in 13.538s, OK, no skips.
- Existing Python 3.11 Docker image, no rebuild. All application code executed through scripts/dev.sh.

## Input limitation and synthetic substitute

Requested artifacts/inputs/multi-person.mp4 is absent on this Mac. Created static-bus-fixture.mp4 inside Docker from existing artifacts/bus.jpg (600 repeated still frames, 640x480, 30 fps). This is a synthetic repeated-still fixture, not a dynamic multi-person accuracy test. Added supported session-provenance.json kind=simulated to each file-input session. Initial acceptance reports without that override defaulted to real; use the *-simulated reports as the correctly classified evidence.

## Run2 results

- run2-log-001: 120 frames completed. stream_latency PASS (p95 .045395583 s), frame_drops PASS (0), too_close_stops PASS for complete coverage with ZERO triggered events. Does not demonstrate exercised too-close behavior. stop_latency and tracker_continuity NOT_MEASURED; overall FAIL / exit 1 as expected.
- run2-log-002: actual terminal Ctrl-C interrupted after 156 frames, exit 130. operator_stop receipt-to-final-journal-STOP .0001375 s (about .14 ms), stop_latency PASS. stream_latency PASS (p95 .05014225 s), frame_drops PASS, too-close coverage PASS with zero events; tracker_continuity NOT_MEASURED. Overall FAIL / exit 1 as expected.
- Existing/new regression tests cover target-lost vs too-close, backwards-compatible journals, triggered gating and bounded stream cleanup. Unit test success is separate from hardware validation.

## Real webcam source-interrupt regression

On logging branch, host helper --fps 15; Docker consumer --track --simulate-follow --max-frames 3000 --max-seconds 60 --no-record.
Sent SIGINT directly to ffmpeg (same signal as Ctrl-C). Measured .043813943862915039 s from source SIGINT to observation of run-status.json, polling at .01 s. STOP logged before status file. Consumer exited 2 / stream disconnected, final speed=0, turn=0, no reconnect, no cleanup errors. Processed 379 frames, replaced 92 frames. No physical actuator control. Source SIGINT is distinct from operator SIGINT delivered to the consumer, so source loss does not create an operator_stop event.

## Docs review

Only 7 documentation files differ from logging branch. Environment -> inputs/tracking -> stream -> simulation/control -> Run2 -> figures ordering is coherent. No source changes made during review.

Correction needed before docs merge: historical Mac develop 131faef Project 3 count is 283, not 276. The already-recorded total 472 is correct: 93 ModelB6 + 96 Agent + 283 P3. Six references contain the wrong P3 count:

- README.md:316
- docs/README.md:40
- docs/PROJECT3.md:23
- projects/project3/README.md:16
- projects/project3/HARDWARE.md:26
- projects/project3/evidence/STATUS.md:9

Source of correct counts: ../develop-health-20261021-131faef/full-tests.log and RESULTS.md. The separate box snapshot 286 tests / skipped=8 was not reproduced here and is retained as that environment's reported result.

Outcome: logging software checks PASS subject to stated missing-video substitution; docs suite PASS with the historical count correction above outstanding. Git working tree unchanged. No PR opened or branch merged.
