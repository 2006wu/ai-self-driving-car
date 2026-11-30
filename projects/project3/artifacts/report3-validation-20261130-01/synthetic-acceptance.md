# Run2 acceptance — simulated

Synthetic/simulated fixture PASS is NOT a hardware acceptance.
These checks measure logged software commands, not physical actuator response.

Source: {"kind":"simulated","source_session":"events-7db06c808d92d914579a8b2be86097815977cf316e4106129024f089999b954d","source_sha256":"2acda70b0f9c681dc9b42d7839288aebd6fa46cf5079d3491d8b3ce67dedaf3f"}

| Item | Status | Measured value | Threshold |
| --- | --- | --- | --- |
| stream_latency | PASS | 0.04 | 0.5 |
| stop_latency | PASS | {"events":1,"max_seconds":0.04000000000000001,"unanswered":0} | 0.2 |
| too_close_stops | PASS | {"events":1,"unmeasured":0,"violations":0} | "zero forward command by next processed frame" |
| frame_drops | PASS | 0.0 | 0.05 |
| tracker_continuity | PASS | {"id_switches":0,"lost_segments":0} | {"id_switches":0,"lost_segments":0} |

Overall: PASS

stream_latency: Acquisition-to-decision age, nearest-rank p95 seconds; full frame coverage required.
stop_latency: Operator receipt to first journalled zero software command; no actuator measurement.
too_close_stops: Full per-frame coverage required. Version 1 journals with zero events pass coverage only; no exercised stop is claimed. Legacy unexercised logs remain NOT_MEASURED.
frame_drops: Latest-frame replacements / (processed + replaced); sensor/upstream drops unknown.
tracker_continuity: Requires selected-target identity annotations; counts tracked-ID changes per identity and loss entries.
