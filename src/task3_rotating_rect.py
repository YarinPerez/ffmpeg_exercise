"""Task 3: Add rotating rectangle overlay to video."""

from pathlib import Path

from .utils import run_ffmpeg, ensure_dir, get_video_duration
from . import config


def create_rotating_overlay(
    input_path: Path,
    output_path: Path,
    rect_width: int = 200,
    rect_height: int = 100,
    color: str = "red",
    opacity: float = 0.7,
    rotation_period: float = 5.0,
) -> None:
    """Create video with a rotating rectangle overlay centered on the frame.

    Filter chain:
    1. color: Generate solid color rectangle
    2. format=rgba: Convert to RGBA for transparency
    3. colorchannelmixer: Set alpha channel for opacity
    4. rotate: Apply time-based rotation
    5. overlay: Composite onto original video

    Args:
        input_path: Path to input video
        output_path: Path for output video
        rect_width: Rectangle width in pixels
        rect_height: Rectangle height in pixels
        color: Rectangle color name
        opacity: Transparency (0.0 = transparent, 1.0 = opaque)
        rotation_period: Seconds for one full 360-degree rotation
    """
    ensure_dir(output_path.parent)

    # Get video duration for color source
    duration = get_video_duration(input_path)

    # Calculate canvas size to accommodate rotation (diagonal + margin)
    canvas_size = int(max(rect_width, rect_height) * 1.5)

    # Build filter_complex string
    filter_complex = (
        f"color=c={color}:s={rect_width}x{rect_height}:d={duration:.2f}:r=60[rect];"
        f"[rect]format=rgba,colorchannelmixer=aa={opacity}[rect_alpha];"
        f"[rect_alpha]rotate=a=2*PI*t/{rotation_period}:c=none:ow={canvas_size}:oh={canvas_size}[rotated];"
        f"[0:v][rotated]overlay=x=(W-w)/2:y=(H-h)/2:shortest=1[out]"
    )

    cmd = [
        "ffmpeg", "-y",
        "-i", str(input_path),
        "-filter_complex", filter_complex,
        "-map", "[out]",
        "-map", "0:a",
        "-c:v", config.VIDEO_CODEC,
        "-crf", str(config.ENCODING_CRF),
        "-preset", config.ENCODING_PRESET,
        "-c:a", "copy",
        str(output_path)
    ]

    print(f"Creating rotating rectangle overlay...")
    print(f"Rectangle: {rect_width}x{rect_height} {color} at {opacity*100:.0f}% opacity")
    print(f"Rotation: 360 degrees every {rotation_period} seconds")
    print(f"Input: {input_path}")
    print(f"Output: {output_path}")
    run_ffmpeg(cmd)
    print(f"Saved: {output_path}")


def run_task3() -> None:
    """Run complete Task 3: rotating rectangle overlay."""
    print("\n" + "=" * 50)
    print("TASK 3: Rotating Rectangle Overlay")
    print("=" * 50)

    create_rotating_overlay(
        input_path=config.INPUT_VIDEO,
        output_path=config.ROTATING_RECT_VIDEO,
        rect_width=config.RECT_WIDTH,
        rect_height=config.RECT_HEIGHT,
        color=config.RECT_COLOR,
        opacity=config.RECT_OPACITY,
        rotation_period=config.ROTATION_PERIOD,
    )

    print("\nTask 3 complete!")


if __name__ == "__main__":
    run_task3()
