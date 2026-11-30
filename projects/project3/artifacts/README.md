# Preserved Report 3 artifacts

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
