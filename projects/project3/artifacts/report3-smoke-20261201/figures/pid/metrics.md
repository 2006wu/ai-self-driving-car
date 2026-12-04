# PID vs rule

Provenance: **synthetic kinematic simulation**. Not a real-hardware result.

Source command: `python -m p3.research.pid_sim --controller both --scenarios straight_walk,turn,stop_go,lateral_step,occlusion,too_close --steps 200 --seed 0 --output <new-file>`

Metrics come from `p3.research.pid_sim.compare`. Settling time is null when the run never settles. Safety stop steps count non-TRACKING predictions. Overshoot is distance closer than desired, and lateral metres past the initial bearing side.

| scenario | controller | centering_rms | distance_rms_m | distance_overshoot_m | lateral_overshoot_m | settling_time_s | safety_stop_steps | safety_pass | min_distance_m | steps | seed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| straight_walk | rule | 0.08877184207698145 | 0.4339253763367369 | 0.06228798775405098 | 0.12869767898761963 | null | 0 | true | 1.7228970206735923 | 200 | 0 |
| straight_walk | pid | 0.039295039019454116 | 0.33140270922554843 | 0.0 | 0.026166382738168348 | 2.6 | 0 | true | 1.8079831720102137 | 200 | 0 |
| turn | rule | 0.08931715865274782 | 0.40259155942971975 | 0.06483903130292101 | 0.1464054659668339 | null | 0 | true | 1.7203459771247223 | 200 | 0 |
| turn | pid | 0.040320912569832244 | 0.32503836132549413 | 0.0 | 0.04798349135276872 | 2.5 | 0 | true | 1.8068077149509782 | 200 | 0 |
| stop_go | rule | 0.07972536267605347 | 0.43382898970172135 | 0.06228798775405098 | 0.12869767898761958 | null | 0 | true | 1.7228970206735923 | 200 | 0 |
| stop_go | pid | 0.03926299184598475 | 0.3355772714810136 | 0.0116192364515042 | 0.025841668678290713 | 2.6 | 0 | true | 1.773565771976139 | 200 | 0 |
| lateral_step | rule | 0.09063755614968727 | 0.43703026652158666 | 0.06342466017285897 | 0.31734209728714813 | null | 0 | true | 1.7217603482547843 | 200 | 0 |
| lateral_step | pid | 0.04627095723432121 | 0.33155575169349977 | 0.0 | 0.17612729972908686 | 6.1000000000000005 | 0 | true | 1.8078405676023466 | 200 | 0 |
| occlusion | rule | 0.12519132344461045 | 2.8796816061054247 | 0.06228798775405098 | 0.8580812325641576 | null | 160 | true | 1.7228970206735923 | 200 | 0 |
| occlusion | pid | 0.11808006672654413 | 2.962131549313777 | 0.0 | 0.8113579620221645 | null | 160 | true | 1.8798617270599811 | 200 | 0 |
| too_close | rule | 0.0 | 0.8408326993435897 | 0.8851850084276432 | 0.0 | null | 0 | true | 0.9 | 200 | 0 |
| too_close | pid | 0.0 | 0.8408326993435897 | 0.8851850084276432 | 0.0 | null | 0 | true | 0.9 | 200 | 0 |
