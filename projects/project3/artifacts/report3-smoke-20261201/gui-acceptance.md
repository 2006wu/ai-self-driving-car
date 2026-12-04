# Run2 acceptance — simulated

Synthetic/simulated fixture PASS is NOT a hardware acceptance.
These checks measure logged software commands, not physical actuator response.

Source: {"kind":"simulated","source_session":"events-03426993be957d4d3f176a71f1b19c318322262ed542e63923c64a55717322fa","source_sha256":"ba66a24e7049e1758298a7c37d74ac4abed8295f6e88fcdda336e470aa6414b9"}

| Item | Status | Measured value | Threshold |
| --- | --- | --- | --- |
| stream_latency | PASS | 0.03827250603353605 | 0.5 |
| stop_latency | PASS | {"events":1,"max_seconds":8.768500993028283e-05,"unanswered":0} | 0.2 |
| too_close_stops | PASS | {"events":0,"unmeasured":0,"violations":0} | "zero forward command by next processed frame" |
| frame_drops | PASS | 0.0 | 0.05 |
| tracker_continuity | NOT_MEASURED | {"id_switches":0,"lost_segments":0} | {"id_switches":0,"lost_segments":0} |

Overall: FAIL

stream_latency: Acquisition-to-decision age, nearest-rank p95 seconds; full frame coverage required.
stop_latency: Operator receipt to first journalled zero software command; no actuator measurement.
too_close_stops: Full per-frame coverage required. Version 1 journals with zero events pass coverage only; no exercised stop is claimed. Legacy unexercised logs remain NOT_MEASURED.
frame_drops: Latest-frame replacements / (processed + replaced); sensor/upstream drops unknown.
tracker_continuity: Requires selected-target identity annotations; counts tracked-ID changes per identity and loss entries.
