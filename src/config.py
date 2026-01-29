"""Configuration constants for FFmpeg video analysis."""

from pathlib import Path

# Base directories
PROJECT_ROOT = Path(__file__).parent.parent
INPUT_DIR = PROJECT_ROOT / "Input"
OUTPUT_DIR = PROJECT_ROOT / "Output"

# Input video
INPUT_VIDEO = INPUT_DIR / "5123969_People_Woman_1920x1080.mp4"

# Output directories
VIDEO_INFO_DIR = OUTPUT_DIR / "video_info"
MOTION_VECTORS_DIR = OUTPUT_DIR / "motion_vectors"
SAMPLE_FRAMES_DIR = MOTION_VECTORS_DIR / "sample_frames"
ROTATING_RECT_DIR = OUTPUT_DIR / "rotating_rectangle"

# Task 1 outputs
METADATA_JSON = VIDEO_INFO_DIR / "metadata.json"
GOP_ANALYSIS_JSON = VIDEO_INFO_DIR / "gop_analysis.json"
FRAME_TYPES_CSV = VIDEO_INFO_DIR / "frame_types.csv"
SUMMARY_REPORT = VIDEO_INFO_DIR / "summary_report.txt"

# Task 2 outputs
MV_VIDEO = MOTION_VECTORS_DIR / "mv_visualization.mp4"

# Task 3 outputs
ROTATING_RECT_VIDEO = ROTATING_RECT_DIR / "rotating_rect.mp4"

# Encoding settings
ENCODING_CRF = 18
ENCODING_PRESET = "medium"
VIDEO_CODEC = "libx264"

# Rotating rectangle settings
RECT_WIDTH = 200
RECT_HEIGHT = 100
RECT_COLOR = "red"
RECT_OPACITY = 0.7
ROTATION_PERIOD = 5.0  # seconds per full rotation
