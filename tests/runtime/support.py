"""Source and build paths shared by the standalone test helpers."""
from pathlib import Path
import os
SOURCE_DIR = Path(os.environ.get("STELLARIUM_SOURCE_DIR", Path(__file__).resolve().parents[3] / "stellarium")).resolve()
BUILD_DIR = Path(os.environ.get("STELLARIUM_BUILD_DIR", SOURCE_DIR / "build")).resolve()
