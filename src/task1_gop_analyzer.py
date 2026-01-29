"""Task 1: GOP structure and frame type analysis."""

import csv
from pathlib import Path
from collections import Counter

from .utils import run_command, save_json, ensure_dir
from . import config


def extract_frame_types(video_path: Path) -> list[dict]:
    """Extract frame-by-frame information using ffprobe.

    Output format (CSV): key_frame, pts_time, pkt_size, pict_type
    """
    cmd = [
        "ffprobe", "-v", "error",
        "-select_streams", "v:0",
        "-show_entries", "frame=key_frame,pict_type,pts_time,pkt_size",
        "-of", "csv=p=0",
        str(video_path)
    ]
    result = run_command(cmd)

    frames = []
    for i, line in enumerate(result.stdout.strip().split("\n")):
        if not line:
            continue
        parts = line.split(",")
        if len(parts) >= 4:
            # Parse pict_type - it may have trailing comma/empty
            pict_type = parts[3].strip() if len(parts) > 3 and parts[3].strip() else "?"
            frames.append({
                "frame_num": i,
                "key_frame": int(parts[0]) if parts[0] else 0,
                "pts_time": float(parts[1]) if parts[1] else 0.0,
                "pkt_size": int(parts[2]) if parts[2] else 0,
                "pict_type": pict_type,
            })
    return frames


def analyze_gop_structure(frames: list[dict]) -> dict:
    """Analyze GOP structure from frame data."""
    i_frame_positions = [f["frame_num"] for f in frames if f["pict_type"] == "I"]

    # Calculate GOP sizes (distance between I-frames)
    gop_sizes = []
    for i in range(1, len(i_frame_positions)):
        gop_sizes.append(i_frame_positions[i] - i_frame_positions[i - 1])

    # Frame type counts
    type_counts = Counter(f["pict_type"] for f in frames)
    total_frames = len(frames)

    # Frame size statistics by type
    size_by_type = {}
    for ptype in ["I", "P", "B"]:
        sizes = [f["pkt_size"] for f in frames if f["pict_type"] == ptype]
        if sizes:
            size_by_type[ptype] = {
                "count": len(sizes),
                "avg_size": sum(sizes) // len(sizes),
                "min_size": min(sizes),
                "max_size": max(sizes),
            }

    # Generate frame pattern (first 50 frames)
    pattern = "".join(f["pict_type"] for f in frames[:50])

    return {
        "total_frames": total_frames,
        "gop_count": len(i_frame_positions),
        "gop_sizes": gop_sizes,
        "avg_gop_size": sum(gop_sizes) // len(gop_sizes) if gop_sizes else 0,
        "min_gop_size": min(gop_sizes) if gop_sizes else 0,
        "max_gop_size": max(gop_sizes) if gop_sizes else 0,
        "i_frame_count": type_counts.get("I", 0),
        "p_frame_count": type_counts.get("P", 0),
        "b_frame_count": type_counts.get("B", 0),
        "i_frame_percentage": round(type_counts.get("I", 0) / total_frames * 100, 2),
        "p_frame_percentage": round(type_counts.get("P", 0) / total_frames * 100, 2),
        "b_frame_percentage": round(type_counts.get("B", 0) / total_frames * 100, 2),
        "frame_pattern_sample": pattern,
        "size_statistics": size_by_type,
        "i_frame_positions": i_frame_positions[:20],  # First 20 I-frame positions
    }


def save_frame_types_csv(frames: list[dict], path: Path) -> None:
    """Save frame types to CSV."""
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["frame_num", "key_frame", "pict_type", "pts_time", "pkt_size"])
        writer.writeheader()
        writer.writerows(frames)


def run_gop_analysis() -> dict:
    """Run GOP analysis and save results."""
    ensure_dir(config.VIDEO_INFO_DIR)

    print("Analyzing frame types and GOP structure...")
    frames = extract_frame_types(config.INPUT_VIDEO)

    # Save frame types CSV
    save_frame_types_csv(frames, config.FRAME_TYPES_CSV)
    print(f"Saved: {config.FRAME_TYPES_CSV}")

    # Analyze GOP
    gop_analysis = analyze_gop_structure(frames)
    save_json(gop_analysis, config.GOP_ANALYSIS_JSON)
    print(f"Saved: {config.GOP_ANALYSIS_JSON}")

    return gop_analysis


if __name__ == "__main__":
    import json
    result = run_gop_analysis()
    print(json.dumps(result, indent=2))
