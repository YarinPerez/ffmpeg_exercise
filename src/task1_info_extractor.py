"""Task 1: Extract video metadata using ffprobe."""

import json
from pathlib import Path

from .utils import run_command, save_json, ensure_dir
from . import config


def extract_full_metadata(video_path: Path) -> dict:
    """Extract complete metadata using ffprobe JSON output."""
    cmd = [
        "ffprobe", "-v", "quiet",
        "-print_format", "json",
        "-show_format",
        "-show_streams",
        str(video_path)
    ]
    result = run_command(cmd)
    return json.loads(result.stdout)


def parse_video_stream(metadata: dict) -> dict | None:
    """Extract video stream information."""
    for stream in metadata.get("streams", []):
        if stream.get("codec_type") == "video":
            return {
                "codec_name": stream.get("codec_name"),
                "codec_long_name": stream.get("codec_long_name"),
                "profile": stream.get("profile"),
                "level": stream.get("level"),
                "width": stream.get("width"),
                "height": stream.get("height"),
                "pix_fmt": stream.get("pix_fmt"),
                "color_space": stream.get("color_space"),
                "color_primaries": stream.get("color_primaries"),
                "color_transfer": stream.get("color_transfer"),
                "frame_rate": stream.get("r_frame_rate"),
                "avg_frame_rate": stream.get("avg_frame_rate"),
                "nb_frames": stream.get("nb_frames"),
                "bit_rate": stream.get("bit_rate"),
                "has_b_frames": stream.get("has_b_frames"),
                "refs": stream.get("refs"),
            }
    return None


def parse_audio_stream(metadata: dict) -> dict | None:
    """Extract audio stream information."""
    for stream in metadata.get("streams", []):
        if stream.get("codec_type") == "audio":
            return {
                "codec_name": stream.get("codec_name"),
                "sample_rate": stream.get("sample_rate"),
                "channels": stream.get("channels"),
                "bit_rate": stream.get("bit_rate"),
            }
    return None


def parse_format_info(metadata: dict) -> dict:
    """Extract format information."""
    fmt = metadata.get("format", {})
    return {
        "filename": fmt.get("filename"),
        "format_name": fmt.get("format_name"),
        "format_long_name": fmt.get("format_long_name"),
        "duration": fmt.get("duration"),
        "size": fmt.get("size"),
        "bit_rate": fmt.get("bit_rate"),
    }


def run_task1_extraction() -> dict:
    """Run full metadata extraction and save results."""
    ensure_dir(config.VIDEO_INFO_DIR)

    print("Extracting video metadata...")
    metadata = extract_full_metadata(config.INPUT_VIDEO)

    # Save raw metadata
    save_json(metadata, config.METADATA_JSON)
    print(f"Saved: {config.METADATA_JSON}")

    # Parse structured info
    video_info = parse_video_stream(metadata)
    audio_info = parse_audio_stream(metadata)
    format_info = parse_format_info(metadata)

    return {
        "video": video_info,
        "audio": audio_info,
        "format": format_info,
    }


if __name__ == "__main__":
    result = run_task1_extraction()
    print(json.dumps(result, indent=2))
