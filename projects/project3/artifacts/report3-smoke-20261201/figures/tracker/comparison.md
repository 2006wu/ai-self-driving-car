# Tracker comparison

Provenance: **synthetic_ground_truth**. Not a real-hardware result.

Source command: `python -m p3.research.tracker_benchmark --seed 2026 --output <new-file>`

In-process call: `p3.research.tracker_benchmark.run_benchmark(seed=2026)`.

Null cells are JSON null. ID switches are the local evaluator count, not real identity.

| scenario | method | seed | ID_switches | IDF1 | ID_precision | ID_recall | track_fragmentations | detection_matches | ground_truth_detections | predicted_detections | annotation_kind |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| crossing | greedy_iou | 2026 | 2 | 0.5666666666666667 | 0.5666666666666667 | 0.5666666666666667 | 0 | 60 | 60 | 60 | synthetic_ground_truth |
| crossing | hungarian | 2026 | 2 | 0.5666666666666667 | 0.5666666666666667 | 0.5666666666666667 | 0 | 60 | 60 | 60 | synthetic_ground_truth |
| crossing | kalman_iou | 2026 | 0 | 1.0 | 1.0 | 1.0 | 0 | 60 | 60 | 60 | synthetic_ground_truth |
| fast_lateral | greedy_iou | 2027 | 24 | 0.2 | 0.2 | 0.2 | 0 | 30 | 30 | 30 | synthetic_ground_truth |
| fast_lateral | hungarian | 2027 | 24 | 0.2 | 0.2 | 0.2 | 0 | 30 | 30 | 30 | synthetic_ground_truth |
| fast_lateral | kalman_iou | 2027 | 0 | 1.0 | 1.0 | 1.0 | 0 | 30 | 30 | 30 | synthetic_ground_truth |
| short_occlusion | greedy_iou | 2028 | 1 | 0.5964912280701754 | 0.6296296296296297 | 0.5666666666666667 | 1 | 27 | 30 | 27 | synthetic_ground_truth |
| short_occlusion | hungarian | 2028 | 1 | 0.5964912280701754 | 0.6296296296296297 | 0.5666666666666667 | 1 | 27 | 30 | 27 | synthetic_ground_truth |
| short_occlusion | kalman_iou | 2028 | 0 | 0.9473684210526315 | 1.0 | 0.9 | 1 | 27 | 30 | 27 | synthetic_ground_truth |
| jitter | greedy_iou | 2029 | 0 | 1.0 | 1.0 | 1.0 | 0 | 30 | 30 | 30 | synthetic_ground_truth |
| jitter | hungarian | 2029 | 0 | 1.0 | 1.0 | 1.0 | 0 | 30 | 30 | 30 | synthetic_ground_truth |
| jitter | kalman_iou | 2029 | 0 | 1.0 | 1.0 | 1.0 | 0 | 30 | 30 | 30 | synthetic_ground_truth |
| dropout | greedy_iou | 2030 | 0 | 0.9655172413793104 | 1.0 | 0.9333333333333333 | 2 | 28 | 30 | 28 | synthetic_ground_truth |
| dropout | hungarian | 2030 | 0 | 0.9655172413793104 | 1.0 | 0.9333333333333333 | 2 | 28 | 30 | 28 | synthetic_ground_truth |
| dropout | kalman_iou | 2030 | 0 | 0.9655172413793104 | 1.0 | 0.9333333333333333 | 2 | 28 | 30 | 28 | synthetic_ground_truth |
