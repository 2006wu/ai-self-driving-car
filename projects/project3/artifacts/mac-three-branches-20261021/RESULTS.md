# Mac branch verification — 2026-10-21

All application tests and CLI smoke checks ran through scripts/dev.sh in the existing Python 3.11 Project 3 Docker image. No rebuild, source changes, hardware capture or real actuator transport.

| Branch | Commit | Docker test-p3 |
| --- | --- | --- |
| codex/project3-too-close-stop | a9bfdda | 250 tests, OK, 0 skips |
| codex/project3-body-interface | dd1059e | 257 tests, OK, 0 skips |
| codex/project3-run2-tooling | 71f2cbf | 256 tests, OK, 0 skips |

Body interface replay-sim (straight_walk, pid, 100 steps): exit 0, ok=90, rate_limited=10, simulation_only=true, transport=mock.
Body interface replay-log (tests/fixtures/body-actions.jsonl): exit 0, rate_limited=2, supervisor_stop=2.
Body interface replay-sim --transport real: correctly refused with exit 2, 'Real transport refused: simulation_only=True'.
Run2 acceptance --help: exit 0, expected CLI options present.

Fresh CLI outputs are under body-sim-001/ and body-log-001/ alongside this file. Test transcripts: too-close-tests.log, body-tests.log, run2-tests.log.

Result: requested individual branch checks PASS. Branches were not merged together locally; README merge resolution remains with the user. This does not establish real hardware acceptance.
