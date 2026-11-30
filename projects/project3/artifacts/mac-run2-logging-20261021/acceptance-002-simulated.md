# Run2 acceptance — simulated

Synthetic/simulated fixture PASS is NOT a hardware acceptance.
These checks measure logged software commands, not physical actuator response.

Source: {"kind":"simulated","source_session":"events-9b9104c349b92e2771e239e29b6347266a7b21d7075732bb3f83d1b5a3a12c4e","source_sha256":"4413c570c127f5bc980d43ce9c8fc0ab9d893b4b84374f8b0abf0a17851cd80a"}

| Item | Status | Measured value | Threshold |
| --- | --- | --- | --- |
| stream_latency | PASS | 0.05014224999467842 | 0.5 |
| stop_latency | PASS | {"events":1,"max_seconds":0.00013749999925494194,"unanswered":0} | 0.2 |
| too_close_stops | PASS | {"events":0,"unmeasured":0,"violations":0} | "zero forward command by next processed frame" |
| frame_drops | PASS | 0.0 | 0.05 |
| tracker_continuity | NOT_MEASURED | {"id_switches":0,"lost_segments":0} | {"id_switches":0,"lost_segments":0} |

Overall: FAIL

stream_latency: Acquisition-to-decision age, nearest-rank p95 seconds; full frame coverage required.
stop_latency: Operator receipt to first journalled zero software command; no actuator measurement.
too_close_stops: Full per-frame coverage required. Version 1 journals with zero events pass coverage only; no exercised stop is claimed. Legacy unexercised logs remain NOT_MEASURED.
frame_drops: Latest-frame replacements / (processed + replaced); sensor/upstream drops unknown.
tracker_continuity: Requires selected-target identity annotations; counts tracked-ID changes per identity and loss entries.
