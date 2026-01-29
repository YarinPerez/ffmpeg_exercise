"""Task 2: Motion vector and macroblock visualization using FFmpeg codecview filter."""

from pathlib import Path

from .utils import run_ffmpeg, ensure_dir
from . import config


def create_mv_visualization(input_path: Path, output_path: Path) -> None:
    """Create video with motion vectors and macroblock boundaries visualized.

    Uses FFmpeg's codecview filter with -flags2 +export_mvs to show:
    - Motion vectors as arrows (pf=P-frame forward, bf=B-frame forward, bb=B-frame backward)
    - Macroblock boundaries as grid lines (block=1)
    """
    ensure_dir(output_path.parent)

    cmd = [
        "ffmpeg", "-y",
        "-flags2", "+export_mvs",
        "-i", str(input_path),
        "-vf", "codecview=mv=pf+bf+bb:block=1",
        "-c:v", config.VIDEO_CODEC,
        "-crf", str(config.ENCODING_CRF),
        "-preset", config.ENCODING_PRESET,
        "-c:a", "copy",
        str(output_path)
    ]

    print(f"Creating motion vector visualization...")
    print(f"Input: {input_path}")
    print(f"Output: {output_path}")
    run_ffmpeg(cmd)
    print(f"Saved: {output_path}")


def extract_sample_frames(input_path: Path, output_dir: Path, num_frames: int = 5) -> None:
    """Extract sample frames with motion vectors for documentation.

    Extracts frames at different positions to show I, P, and B frame visualizations.
    """
    ensure_dir(output_dir)

    # Extract frames from different positions in the video
    # Frame 0 is usually I-frame, later frames show P and B frames
    positions = [0, 30, 60, 90, 120]  # Frame numbers to extract

    cmd = [
        "ffmpeg", "-y",
        "-flags2", "+export_mvs",
        "-i", str(input_path),
        "-vf", f"codecview=mv=pf+bf+bb:block=1,select='eq(n\\,{positions[0]})+eq(n\\,{positions[1]})+eq(n\\,{positions[2]})+eq(n\\,{positions[3]})+eq(n\\,{positions[4]})'",
        "-vsync", "0",
        str(output_dir / "mv_frame_%03d.png")
    ]

    print(f"Extracting sample frames with motion vectors...")
    run_ffmpeg(cmd)
    print(f"Saved sample frames to: {output_dir}")


def run_task2() -> None:
    """Run complete Task 2: motion vector visualization."""
    print("\n" + "=" * 50)
    print("TASK 2: Motion Vector Visualization")
    print("=" * 50)

    # Create full visualization video
    create_mv_visualization(config.INPUT_VIDEO, config.MV_VIDEO)

    # Extract sample frames for documentation
    extract_sample_frames(config.INPUT_VIDEO, config.SAMPLE_FRAMES_DIR)

    print("\nTask 2 complete!")


if __name__ == "__main__":
    run_task2()
