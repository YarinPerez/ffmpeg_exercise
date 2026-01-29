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
    border_thickness: int = 4,
) -> None:
    """Create video with a rotating rectangle border overlay centered on the frame.

    Filter chain:
    1. color: Generate transparent canvas
    2. drawbox: Draw rectangle border (outline only)
    3. rotate: Apply time-based rotation with transparent background
    4. overlay: Composite onto original video

    Args:
        input_path: Path to input video
        output_path: Path for output video
        rect_width: Rectangle width in pixels
        rect_height: Rectangle height in pixels
        color: Rectangle border color name
        opacity: Transparency (0.0 = transparent, 1.0 = opaque)
        rotation_period: Seconds for one full 360-degree rotation
        border_thickness: Border line thickness in pixels
    """
    ensure_dir(output_path.parent)

    # Get video duration for color source
    duration = get_video_duration(input_path)

    # Calculate canvas size to accommodate rotation (diagonal + margin)
    canvas_size = int((rect_width**2 + rect_height**2)**0.5 + 20)

    # Build filter_complex string
    # 1. Create solid color rectangle, use geq to make center transparent (border only)
    # 2. Rotate with explicit transparent background (0x00000000)
    # 3. Overlay on video
    t = border_thickness
    inner_x_max = rect_width - t - 1
    inner_y_max = rect_height - t - 1
    alpha_int = int(opacity * 255)

    filter_complex = (
        f"color=c={color}:s={rect_width}x{rect_height}:d={duration:.2f}:r=60,format=rgba,"
        f"geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':"
        f"a='if(between(X,{t},{inner_x_max})*between(Y,{t},{inner_y_max}),0,{alpha_int})'[rect];"
        f"[rect]rotate=a=2*PI*t/{rotation_period}:c=0x00000000:ow={canvas_size}:oh={canvas_size}[rotated];"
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

    print(f"Creating rotating rectangle border overlay...")
    print(f"Rectangle: {rect_width}x{rect_height} {color} border ({border_thickness}px) at {opacity*100:.0f}% opacity")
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
