# 2D to Anaglyph 3D Video Converter

This tool converts standard 2D videos into red/cyan anaglyph 3D videos using the **Depth Anything V2** AI model. It features temporally consistent depth map generation (via EMA smoothing) for a stable, high-quality 3D effect.

## Flowchart
```
input.mp4
    │
    ▼
Depth Anything V2 (AI depth estimation)
    │
    ▼
Temporally consistent depth (EMA smoothing)
    │
    ▼
Depth-aware stereo synthesis
    │
    ├── Left eye
    └── Right eye
           │
           ▼
     Red/Cyan Anaglyph
           │
           ▼
output_3d_anaglyph.mp4
```

## Setup (using `uv`)

This project uses [`uv`](https://github.com/astral-sh/uv) for extremely fast dependency and virtual environment management.

1.  **Install `uv`** (if you don't have it):
    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```
2.  **Create a virtual environment & sync dependencies**:
    ```bash
    uv venv
    uv sync
    ```
    *Note: `uv sync` will automatically create the environment and install dependencies defined in `pyproject.toml`.*
3.  **Activate the environment**:
    - **macOS/Linux**: `source .venv/bin/activate`
    - **Windows**: `.venv\Scripts\activate`

## Usage

Place an `input.mp4` file in the same directory, or specify paths manually.

```bash
uv run python main.py
```

Or, specify the input and output:

```bash
uv run python main.py --input path/to/my_video.mp4 --output output_3d.mp4
```

## Configuration
You can tweak the 3D effect and temporal smoothing in `converter/config.py`:
- `STEREO_STRENGTH`: Adjust the intensity of the 3D depth (default `0.025`).
- `TEMPORAL_SMOOTHING`: Control the EMA smoothing factor to reduce flicker (default `0.5`).
