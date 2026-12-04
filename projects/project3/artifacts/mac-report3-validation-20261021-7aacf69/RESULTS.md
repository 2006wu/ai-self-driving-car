# Mac Report 3 figure verification — 2026-10-21

Branch cursor/report3-figures-744d, commit 7aacf69.

- Rebuilt Project 3 image with ./scripts/dev.sh build project3. matplotlib 3.9.4 installed; pip check passed.
- ./scripts/dev.sh test-p3: Ran 240 tests in 13.111s, OK, no skips or failures (test-p3.log).
- ./scripts/dev.sh p3-python -m p3.research.report3_figures --output artifacts/report3-draft-001: exit 0. New output contains bc/, pid/, tracker/, evidence/, summary.md and run.json.
- Visually inspected tracker/id_switches.png, pid/trajectories/turn.png and bc/heldout_centering_rms.png. Text, axes and legend fit; plots are nonempty and plausibly reflect synthetic metrics. Minor readability issue: all tracker methods share the same blue fill.
- summary.md explicitly separates synthetic/simulated results from cited evidence. Real hardware is NOT TESTED; missing stream stop-latency is NOT AVAILABLE. No physical hardware was exercised by this verification.

Result: PASS for requested Docker test and draft-generation smoke checks. No source modifications.
