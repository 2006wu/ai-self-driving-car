# Mac webcam acceptance — 2026-10-21

Branch: codex/project3-camera-stream, commit 4246f9f.
Host ffmpeg installed using Homebrew from fish: 9.0.2_1.
Real camera capture; inference/tracking/local follow simulation in Docker. No physical control.

- Default helper (640x480, 15 fps) failed with AVFoundation unsupported-framerate error (exit 251), despite device mode range listing 15–30 fps.
- Helper with --fps 30 captured successfully.
- artifacts/mac-stream-acceptance-001: 300 frames, frame_limit, PASS, clean resource cleanup.
- artifacts/mac-stream-disconnect-002: Ctrl-C during capture, but consumer reached 300-frame limit; not accepted as disconnect verification.
- artifacts/mac-stream-disconnect-003: repeated with --max-frames 3000 --max-seconds 60 to avoid frame-limit masking. Ctrl-C sent after frame 95 at approximately session time 4.7 seconds. ffmpeg exited after draining more output; consumer processed 606 frames and terminated at 29.21 seconds with exit 2, stream disconnected, no cleanup errors. Final simulated_control is STOP with speed=0 and turn=0. No automatic reconnect occurred.

Result: real camera transport works with --fps 30. Prompt stop after bridge Ctrl-C FAILED: approximately 24.5 seconds until consumer STOP, including bridge shutdown and buffered-frame draining. Actual sensor freshness is not established by the local acquisition timeout. Do not mark full hardware acceptance PASS.
