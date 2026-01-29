# Product Requirements Document (PRD)
## FFmpeg Video Analysis Project

---

## 1. Project Overview

This project demonstrates advanced video analysis and manipulation using FFmpeg, a powerful multimedia framework. The project serves as an educational resource for understanding video compression concepts, codec internals, and video processing techniques.

**Input Video:** `Input/5123969_People_Woman_1920x1080.mp4`
- Source: [Freepik - Woman Cutting Avocado](https://www.freepik.com/free-video/woman-cutting-avocado_1742462)
- Resolution: 1920x1080 (Full HD)
- Frame Rate: 59.94 fps
- Codec: H.264/AVC
- Duration: ~85 seconds

---

## 2. Educational Background

### 2.1 Video Compression Fundamentals

#### What is a GOP (Group of Pictures)?
A GOP is a sequence of frames in a compressed video stream. It starts with an **I-frame** (Intra-coded frame) and contains dependent **P-frames** and **B-frames**. The GOP structure significantly affects:
- **Compression efficiency**: Longer GOPs = better compression
- **Seeking performance**: Shorter GOPs = faster random access
- **Error resilience**: I-frames provide recovery points

#### Frame Types

| Frame Type | Full Name | Description |
|------------|-----------|-------------|
| **I-frame** | Intra-coded | Complete image, no dependencies. Like a JPEG snapshot. |
| **P-frame** | Predicted | References previous frames. Contains motion vectors and residual data. |
| **B-frame** | Bi-directional | References both past and future frames. Highest compression. |

#### Motion Vectors
Motion vectors describe how macroblocks move between frames:
- **Forward MV**: Points to a block in a previous reference frame
- **Backward MV**: Points to a block in a future reference frame
- Used by P-frames (forward only) and B-frames (both directions)

#### Macroblocks
In H.264, video frames are divided into 16x16 pixel blocks called macroblocks:
- Each macroblock can be further subdivided (16x8, 8x16, 8x8, etc.)
- Macroblocks are the basic unit for motion compensation
- Modern codecs (H.265/HEVC) use variable-size Coding Tree Units (CTUs)

---

## 3. Project Tasks

### 3.1 Task 1: Video Information Extraction

**Objective:** Extract comprehensive technical metadata from the input video using ffprobe.

**Required Information:**

| Category | Parameters |
|----------|------------|
| **Basic** | Resolution, aspect ratio, frame rate, duration, total frames |
| **Bitrate** | Overall bitrate, video bitrate, audio bitrate |
| **Codec** | Codec name, profile, level |
| **Color** | Pixel format, color space, color primaries, color transfer |
| **GOP** | GOP size, I-frame interval, B-frame depth |
| **Frame Analysis** | I/P/B frame counts, distribution percentages, frame size statistics |

**Output Files:**
- `Output/video_info/metadata.json` - Complete ffprobe JSON output
- `Output/video_info/gop_analysis.json` - Structured GOP analysis
- `Output/video_info/frame_types.csv` - Frame-by-frame type listing
- `Output/video_info/summary_report.txt` - Human-readable summary

### 3.2 Task 2: Macroblock and Motion Vector Visualization

**Objective:** Create a video that visualizes the internal compression structure by overlaying macroblocks and motion vectors.

**Visualization Elements:**
- **Macroblock boundaries**: Grid lines showing 16x16 block divisions
- **Motion vectors**: Arrows showing prediction directions
  - Forward P-frame MVs (green)
  - Forward B-frame MVs (blue)
  - Backward B-frame MVs (red)

**Technical Approach:**
- Use FFmpeg's `codecview` filter with `-flags2 +export_mvs`
- This requires decoding the video and extracting MV data
- Re-encode with visualization overlay

**Output Files:**
- `Output/motion_vectors/mv_visualization.mp4` - Full video with MV overlay
- `Output/motion_vectors/sample_frames/` - PNG screenshots for documentation

### 3.3 Task 3: Rotating Rectangle Overlay

**Objective:** Add an animated rotating rectangle to the video center and re-compress.

**Animation Specifications:**
- Rectangle size: 200x100 pixels
- Color: Red with 70% opacity
- Position: Centered on video
- Rotation: 360 degrees every 5 seconds (continuous)
- Output codec: H.264 with CRF 18 (high quality)

**Technical Approach:**
- Generate rectangle using `color` filter
- Apply rotation using `rotate` filter with time-based expression
- Composite using `overlay` filter
- Re-encode with libx264

**Output Files:**
- `Output/rotating_rectangle/rotating_rect.mp4` - Final compressed video

---

## 4. Technical Requirements

### 4.1 Dependencies
- **FFmpeg 7.0+** with libx264 encoder
- **Python 3.10+** with uv virtual environment
- **Libraries:** matplotlib, pandas

### 4.2 Code Organization
- Maximum 150 lines per source file
- Modular design with separate files for each task
- Configuration centralized in `src/config.py`

### 4.3 Output Requirements
- All results saved to `Output/` directory
- JSON format for structured data
- CSV format for tabular frame data
- PNG format for sample images
- MP4 format for video outputs

---

## 5. Success Criteria

### Task 1
- [ ] Correctly extracts all metadata fields
- [ ] GOP analysis shows accurate I-frame intervals
- [ ] Frame type distribution matches actual video
- [ ] All output files generated successfully

### Task 2
- [ ] Motion vectors visible as directional arrows
- [ ] Macroblock grid visible on all frames
- [ ] P-frame and B-frame MVs distinguishable
- [ ] Output video plays without errors

### Task 3
- [ ] Rectangle rotates smoothly at specified speed
- [ ] Rectangle centered on video frame
- [ ] Semi-transparent overlay effect visible
- [ ] Output compressed with H.264

---

## 6. Educational Value

This project teaches:
1. **Video compression theory** - Understanding GOP, frame types, motion estimation
2. **FFmpeg proficiency** - Using ffprobe, filters, filter_complex
3. **Python automation** - Scripting FFmpeg workflows
4. **Data analysis** - Processing and visualizing video statistics

---

## 7. References

- [FFmpeg Documentation](https://ffmpeg.org/documentation.html)
- [FFmpeg Filters - codecview](https://ffmpeg.org/ffmpeg-filters.html#codecview)
- [H.264 Specification Overview](https://www.itu.int/rec/T-REC-H.264)
- [Video Compression Explained](https://sidbala.com/h-264-is-magic/)
