# FFmpeg Video Analysis Project

A comprehensive FFmpeg-based video analysis tool that extracts metadata, visualizes motion vectors, and adds animated overlays.

## Video Source

**Input Video:** `5123969_People_Woman_1920x1080.mp4`

![Input Video Preview](Input/input_preview.gif)

**Source:** [Freepik - Woman Cutting Avocado](https://www.freepik.com/free-video/woman-cutting-avocado_1742462)

---

## Tasks Overview

### Task 1: Video Information Extraction
Extracts comprehensive metadata including GOP structure, frame types, codec information, and color space.

### Task 2: Motion Vector Visualization
Visualizes macroblocks and motion vectors using FFmpeg's `codecview` filter.

### Task 3: Rotating Rectangle Overlay
Adds an animated rotating rectangle overlay to the video center.

---

## Results

### Task 1: Video Metadata

| Property | Value |
|----------|-------|
| **Resolution** | 1920x1080 |
| **Frame Rate** | 59.94 fps (60000/1001) |
| **Duration** | 84.88 seconds |
| **Total Frames** | 5,088 |
| **Codec** | H.264 / AVC |
| **Profile** | High |
| **Level** | 4.2 |
| **Pixel Format** | YUV420p |
| **Color Space** | BT.709 |
| **Video Bitrate** | 12,078 kbps |
| **B-frame Depth** | 2 |

### GOP Structure Analysis

| Metric | Value |
|--------|-------|
| **GOP Size** | 250 frames (constant) |
| **Number of GOPs** | 21 |
| **I-frames** | 21 (0.41%) |
| **P-frames** | 1,282 (25.20%) |
| **B-frames** | 3,785 (74.39%) |

**Frame Pattern:** `IBBBPBBBPBBBPBBBPBBBPBBB...`

The video uses a standard H.264 encoding pattern with:
- One I-frame every 250 frames (~4.17 seconds at 59.94 fps)
- 3 B-frames between each P-frame
- High B-frame ratio (74%) for efficient compression

### Frame Size Statistics

| Frame Type | Average Size | Min Size | Max Size |
|------------|-------------|----------|----------|
| I-frames | 224 KB | 99 KB | 281 KB |
| P-frames | 54 KB | 8 KB | 82 KB |
| B-frames | 13 KB | 1 KB | 31 KB |

---

### Task 2: Motion Vector Visualization

The motion vector visualization shows:
- **Green arrows**: Forward motion vectors from P-frames
- **Blue arrows**: Forward motion vectors from B-frames
- **Red arrows**: Backward motion vectors from B-frames
- **Grid lines**: 16x16 macroblock boundaries

#### Video Preview (5 seconds)

![Motion Vector Visualization](Output/motion_vectors/mv_preview.gif)

*Full video: [mv_visualization.mp4](Output/motion_vectors/mv_visualization.mp4) | Preview: 

https://github.com/user-attachments/assets/f40acae1-2667-46ff-ba8e-b061830a2e4e

*

#### Sample Frames with Motion Vectors

| Frame 1 (I-frame) | Frame 2 |
|-------------------|---------|
| ![MV Frame 1](Output/motion_vectors/sample_frames/mv_frame_001.png) | ![MV Frame 2](Output/motion_vectors/sample_frames/mv_frame_002.png) |

| Frame 3 | Frame 4 |
|---------|---------|
| ![MV Frame 3](Output/motion_vectors/sample_frames/mv_frame_003.png) | ![MV Frame 4](Output/motion_vectors/sample_frames/mv_frame_004.png) |

| Frame 5 |
|---------|
| ![MV Frame 5](Output/motion_vectors/sample_frames/mv_frame_005.png) |

#### Understanding Motion Vectors

Motion vectors (MVs) indicate how blocks of pixels move between frames:
- **P-frames** use forward prediction only (reference past frames)
- **B-frames** use bidirectional prediction (reference both past and future frames)
- Larger MVs indicate more motion; dense MVs indicate complex movement

---

### Task 3: Rotating Rectangle

A semi-transparent red rectangle (200x100 pixels) rotates at the video center:
- **Color:** Red at 70% opacity
- **Rotation:** 360 degrees every 5 seconds
- **Position:** Centered on frame

#### Video Preview (5 seconds)

![Rotating Rectangle](Output/rotating_rectangle/rotating_preview.gif)

*Full video: [rotating_rect.mp4](Output/rotating_rectangle/rotating_rect.mp4) | Preview: 

https://github.com/user-attachments/assets/858346ee-67d9-486d-83f4-01cdbc6c8c51

*

---

## Installation

### Prerequisites
- FFmpeg 7.0+ with libx264
- Python 3.10+
- uv package manager

### Setup

```bash
# Install dependencies
uv sync

# Run all tasks
uv run python -m src.main

# Run specific task
uv run python -m src.main --task 1  # Video info only
uv run python -m src.main --task 2  # Motion vectors only
uv run python -m src.main --task 3  # Rotating rectangle only
```

---

## Output Files

```
Output/
├── video_info/
│   ├── metadata.json        # Complete ffprobe output
│   ├── gop_analysis.json    # GOP structure analysis
│   ├── frame_types.csv      # Frame-by-frame data
│   └── summary_report.txt   # Human-readable report
├── motion_vectors/
│   ├── mv_visualization.mp4 # Video with MV overlay
│   └── sample_frames/       # PNG screenshots
└── rotating_rectangle/
    └── rotating_rect.mp4    # Video with rotating overlay
```

---

## FFmpeg Commands Reference

### Extract Metadata
```bash
ffprobe -v quiet -print_format json -show_format -show_streams input.mp4
```

### Extract Frame Types
```bash
ffprobe -v error -select_streams v:0 \
  -show_entries frame=key_frame,pict_type,pts_time,pkt_size \
  -of csv=p=0 input.mp4
```

### Motion Vector Visualization
```bash
ffmpeg -flags2 +export_mvs -i input.mp4 \
  -vf "codecview=mv=pf+bf+bb:block=1" \
  -c:v libx264 -crf 18 output.mp4
```

### Rotating Rectangle Overlay
```bash
ffmpeg -i input.mp4 -filter_complex "
  color=c=red:s=200x100:d=85:r=60[rect];
  [rect]format=rgba,colorchannelmixer=aa=0.7[rect_alpha];
  [rect_alpha]rotate=a=2*PI*t/5:c=none:ow=300:oh=300[rotated];
  [0:v][rotated]overlay=x=(W-w)/2:y=(H-h)/2:shortest=1[out]
" -map "[out]" -map 0:a -c:v libx264 -crf 18 output.mp4
```

---

## Educational Background

### Video Compression Concepts

**GOP (Group of Pictures):** A sequence starting with an I-frame, containing dependent P and B frames. Longer GOPs improve compression but reduce seeking performance.

**Frame Types:**
- **I-frame (Intra):** Complete image, no dependencies
- **P-frame (Predicted):** References previous frames via forward motion vectors
- **B-frame (Bidirectional):** References both past and future frames

**Macroblocks:** In H.264, frames are divided into 16x16 pixel blocks. Each macroblock is independently encoded with its own motion vectors.

**Motion Estimation:** The encoder searches for similar blocks in reference frames. The displacement is stored as a motion vector, and only the residual difference is encoded.

---

## Project Structure

```
ffmpeg_exercise/
├── docs/
│   ├── PRD.md           # Product requirements
│   ├── TASKS.md         # Implementation tasks
│   └── PLANNING.md      # Architecture document
├── src/
│   ├── config.py        # Configuration constants
│   ├── task1_info_extractor.py
│   ├── task1_gop_analyzer.py
│   ├── task1_report.py
│   ├── task2_mv_visualizer.py
│   ├── task3_rotating_rect.py
│   ├── utils.py
│   └── main.py
├── Input/
│   └── 5123969_People_Woman_1920x1080.mp4
├── Output/
├── README.md
└── pyproject.toml
```

---

## References

- [FFmpeg Documentation](https://ffmpeg.org/documentation.html)
- [FFmpeg Filters - codecview](https://ffmpeg.org/ffmpeg-filters.html#codecview)
- [H.264 Video Compression](https://www.itu.int/rec/T-REC-H.264)
- [Understanding Video Compression](https://sidbala.com/h-264-is-magic/)
