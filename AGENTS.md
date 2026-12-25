# AGENTS.md

Real-time moving object detection from a video stream using YOLO (ultralytics) and OpenCV, displayed in a frameless pygame window.

## Stack

- Python 3.13+ (`.python-version`)
- Package manager: `uv` (no packaging — `package = false`)
- Main deps: `ultralytics` (YOLO model), `opencv-python` (video capture), `pygame-ce` (frameless display window)
- Dev deps: `ruff` (lint/format), `pip-audit` (vulnerability scanning)
- Entry point: `src/main.py`
- Model weights: `src/yolo26n.pt` (downloaded automatically on first run)

## Commands

```bash
uv sync              # Install dependencies
uv run src/main.py   # Run the app (webcam feed)
uv run ruff check    # Lint
uv run ruff format   # Format
uv run pip-audit     # Scan for known vulnerabilities
```

## Project layout

```
src/
  main.py       # Single-file app: capture -> YOLO track -> draw -> pygame display
  yolo26n.pt    # YOLO model weights (do not commit changes to this)
```

## Code style

- No tests — this is a demo app; verify changes by running `uv run src/main.py`
- Ruff defaults (no custom config); line length 88
- Keep `src/main.py` self-contained; avoid adding modules unless the file grows past ~100 lines
- All tunables (SOURCE, MIN_MOVE, class filter) are module-level constants at the top of `main.py`

## Display

- Uses `pygame.NOFRAME` for a borderless, decoration-free window sized to the video frame
- OpenCV frames (BGR) are blitted to the pygame surface via `pygame.image.frombuffer`
- Quit keys: `q`, `Esc`, or window close event

## Notes

- `SOURCE = 0` means webcam; can be a file path or RTSP URL
- Pillow is a transitive dep (via ultralytics/torchvision); if `pip-audit` flags it, add `override-dependencies = ["pillow>=<fixed-version>"]` under `[tool.uv]`
