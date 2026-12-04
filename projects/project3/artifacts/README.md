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
