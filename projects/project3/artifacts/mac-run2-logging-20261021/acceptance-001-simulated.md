# Run2 acceptance — simulated

Synthetic/simulated fixture PASS is NOT a hardware acceptance.
These checks measure logged software commands, not physical actuator response.

Source: {"kind":"simulated","source_session":"events-183219c7580ee89e91d3ef519dc4a32a03bd47ef9a9b807ba6178ef2519b9de2","source_sha256":"fb746ce997cfd141924050e6c6dfe3c978a9945ad11a34429afbebc9115a966e"}

| Item | Status | Measured value | Threshold |
| --- | --- | --- | --- |
| stream_latency | PASS | 0.04539558300166391 | 0.5 |
| stop_latency | NOT_MEASURED | {"events":0,"max_seconds":null,"unanswered":0} | 0.2 |
| too_close_stops | PASS | {"events":0,"unmeasured":0,"violations":0} | "zero forward command by next processed frame" |
| frame_drops | PASS | 0.0 | 0.05 |
| tracker_continuity | NOT_MEASURED | {"id_switches":0,"lost_segments":0} | {"id_switches":0,"lost_segments":0} |

Overall: FAIL

stream_latency: Acquisition-to-decision age, nearest-rank p95 seconds; full frame coverage required.
stop_latency: Operator receipt to first journalled zero software command; no actuator measurement.
too_close_stops: Full per-frame coverage required. Version 1 journals with zero events pass coverage only; no exercised stop is claimed. Legacy unexercised logs remain NOT_MEASURED.
frame_drops: Latest-frame replacements / (processed + replaced); sensor/upstream drops unknown.
tracker_continuity: Requires selected-target identity annotations; counts tracked-ID changes per identity and loss entries.
