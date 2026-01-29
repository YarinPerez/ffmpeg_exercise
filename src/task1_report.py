"""Task 1: Generate human-readable summary report."""

from pathlib import Path

from .utils import load_json, ensure_dir
from . import config


def generate_summary_report(metadata: dict, gop_analysis: dict) -> str:
    """Generate a formatted summary report."""
    video = metadata.get("video", {}) or {}
    audio = metadata.get("audio", {}) or {}
    fmt = metadata.get("format", {}) or {}

    lines = [
        "=" * 60,
        "VIDEO ANALYSIS SUMMARY REPORT",
        "=" * 60,
        "",
        "FILE INFORMATION",
        "-" * 40,
        f"Filename: {Path(fmt.get('filename', 'N/A')).name}",
        f"Format: {fmt.get('format_long_name', 'N/A')}",
        f"Duration: {float(fmt.get('duration', 0)):.2f} seconds",
        f"File Size: {int(fmt.get('size', 0)) / (1024*1024):.2f} MB",
        f"Overall Bitrate: {int(fmt.get('bit_rate', 0)) / 1000:.0f} kbps",
        "",
        "VIDEO STREAM",
        "-" * 40,
        f"Codec: {video.get('codec_name', 'N/A')} ({video.get('codec_long_name', 'N/A')})",
        f"Profile: {video.get('profile', 'N/A')}",
        f"Level: {video.get('level', 'N/A')}",
        f"Resolution: {video.get('width', 'N/A')}x{video.get('height', 'N/A')}",
        f"Pixel Format: {video.get('pix_fmt', 'N/A')}",
        f"Color Space: {video.get('color_space', 'N/A')}",
        f"Color Primaries: {video.get('color_primaries', 'N/A')}",
        f"Color Transfer: {video.get('color_transfer', 'N/A')}",
        f"Frame Rate: {video.get('frame_rate', 'N/A')}",
        f"Total Frames: {video.get('nb_frames', 'N/A')}",
        f"Video Bitrate: {int(video.get('bit_rate', 0) or 0) / 1000:.0f} kbps",
        f"B-frame Depth: {video.get('has_b_frames', 'N/A')}",
        f"Reference Frames: {video.get('refs', 'N/A')}",
        "",
        "AUDIO STREAM",
        "-" * 40,
        f"Codec: {audio.get('codec_name', 'N/A')}",
        f"Sample Rate: {audio.get('sample_rate', 'N/A')} Hz",
        f"Channels: {audio.get('channels', 'N/A')}",
        f"Audio Bitrate: {int(audio.get('bit_rate', 0) or 0) / 1000:.0f} kbps",
        "",
        "GOP STRUCTURE",
        "-" * 40,
        f"Total Frames: {gop_analysis.get('total_frames', 'N/A')}",
        f"Number of GOPs: {gop_analysis.get('gop_count', 'N/A')}",
        f"Average GOP Size: {gop_analysis.get('avg_gop_size', 'N/A')} frames",
        f"Min GOP Size: {gop_analysis.get('min_gop_size', 'N/A')} frames",
        f"Max GOP Size: {gop_analysis.get('max_gop_size', 'N/A')} frames",
        "",
        "FRAME TYPE DISTRIBUTION",
        "-" * 40,
        f"I-frames: {gop_analysis.get('i_frame_count', 0)} ({gop_analysis.get('i_frame_percentage', 0):.2f}%)",
        f"P-frames: {gop_analysis.get('p_frame_count', 0)} ({gop_analysis.get('p_frame_percentage', 0):.2f}%)",
        f"B-frames: {gop_analysis.get('b_frame_count', 0)} ({gop_analysis.get('b_frame_percentage', 0):.2f}%)",
        "",
        "FRAME PATTERN (first 50 frames)",
        "-" * 40,
        gop_analysis.get('frame_pattern_sample', 'N/A'),
        "",
        "FRAME SIZE STATISTICS",
        "-" * 40,
    ]

    size_stats = gop_analysis.get('size_statistics', {})
    for ftype in ["I", "P", "B"]:
        if ftype in size_stats:
            stats = size_stats[ftype]
            lines.append(f"{ftype}-frames: avg={stats['avg_size']//1024}KB, "
                        f"min={stats['min_size']//1024}KB, max={stats['max_size']//1024}KB")

    lines.extend(["", "=" * 60])
    return "\n".join(lines)


def save_summary_report(metadata: dict, gop_analysis: dict) -> None:
    """Generate and save the summary report."""
    ensure_dir(config.VIDEO_INFO_DIR)
    report = generate_summary_report(metadata, gop_analysis)
    with open(config.SUMMARY_REPORT, "w") as f:
        f.write(report)
    print(f"Saved: {config.SUMMARY_REPORT}")


if __name__ == "__main__":
    # Load existing data and generate report
    from .task1_info_extractor import run_task1_extraction
    from .task1_gop_analyzer import run_gop_analysis

    metadata = run_task1_extraction()
    gop_analysis = run_gop_analysis()
    save_summary_report(metadata, gop_analysis)
