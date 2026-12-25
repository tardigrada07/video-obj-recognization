# Video Object Recognition

Real-time moving object detection from a video stream. Identifies and tracks objects (person, bicycle, car, motorcycle, bus, truck) and draws bounding boxes around those that move.

## Requirements

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) package manager
- A webcam, video file, or RTSP stream URL

## Install

```bash
uv sync
```

## Run

```bash
uv run src/main.py
```

A frameless window opens showing the video feed. Moving objects are highlighted with green bounding boxes and labels. Press `q`, `Esc`, or close the window to quit.

## Configuration

Edit the constants at the top of `src/main.py`:

| Constant   | Default | Description                                    |
|------------|---------|------------------------------------------------|
| `SOURCE`   | `0`     | `0` for webcam, or a file path / RTSP URL      |
| `MIN_MOVE` | `15`    | Minimum displacement in pixels to count as movement |

## Development

```bash
uv run ruff check    # Lint
uv run ruff format   # Format
uv run pip-audit     # Scan dependencies for known vulnerabilities
```
