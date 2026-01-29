# Planning and Architecture Document
## FFmpeg Video Analysis Project

---

## 1. System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         main.py                                 │
│                    (Entry Point & CLI)                          │
└─────────────────────────┬───────────────────────────────────────┘
                          │
        ┌─────────────────┼─────────────────┐
        │                 │                 │
        ▼                 ▼                 ▼
┌───────────────┐ ┌───────────────┐ ┌───────────────┐
│    Task 1     │ │    Task 2     │ │    Task 3     │
│ Info Extract  │ │ MV Visualize  │ │ Rotate Rect   │
└───────┬───────┘ └───────┬───────┘ └───────┬───────┘
        │                 │                 │
        └─────────────────┼─────────────────┘
                          │
                          ▼
                   ┌─────────────┐
                   │  config.py  │
                   │  utils.py   │
                   └─────────────┘
                          │
                          ▼
                   ┌─────────────┐
                   │   FFmpeg    │
                   │   ffprobe   │
                   └─────────────┘
```

---

## 2. Module Descriptions

### 2.1 config.py (~50 lines)
Central configuration module containing:
- Input/output directory paths
- Video file paths
- FFmpeg/ffprobe binary paths
- Encoding parameters (CRF, preset, codec)
- Filter configurations

### 2.2 utils.py (~60 lines)
Common utilities:
- `run_command()` - Execute subprocess with error handling
- `ensure_dir()` - Create directories if needed
- `get_video_duration()` - Quick duration extraction

### 2.3 task1_info_extractor.py (~100 lines)
Metadata extraction:
- `extract_stream_info()` - Full ffprobe JSON extraction
- `parse_video_stream()` - Parse video stream data
- `parse_audio_stream()` - Parse audio stream data
- `save_metadata()` - Write metadata.json

### 2.4 task1_gop_analyzer.py (~80 lines)
GOP and frame analysis:
- `extract_frame_types()` - Get frame-by-frame types
- `analyze_gop_structure()` - Calculate GOP sizes
- `generate_statistics()` - Frame distribution stats
- `save_analysis()` - Write gop_analysis.json, frame_types.csv

### 2.5 task2_mv_visualizer.py (~80 lines)
Motion vector visualization:
- `create_mv_video()` - Generate video with MV overlay
- `extract_sample_frames()` - Save sample PNGs

### 2.6 task3_rotating_rect.py (~100 lines)
Rotating rectangle overlay:
- `create_rotating_overlay()` - Generate rotated rectangle video

### 2.7 main.py (~80 lines)
Main entry point:
- Argument parsing
- Task orchestration
- Progress reporting

---

## 3. FFmpeg Command Reference

### 3.1 Task 1: Metadata Extraction

**Complete metadata (JSON):**
```bash
ffprobe -v quiet \
  -print_format json \
  -show_format \
  -show_streams \
  INPUT.mp4
```

**Frame types (CSV):**
```bash
ffprobe -v error \
  -select_streams v:0 \
  -show_entries frame=key_frame,pict_type,coded_picture_number,pts_time,pkt_size \
  -of csv=p=0 \
  INPUT.mp4
```

### 3.2 Task 2: Motion Vector Visualization

**Full command:**
```bash
ffmpeg -y \
  -flags2 +export_mvs \
  -i INPUT.mp4 \
  -vf "codecview=mv=pf+bf+bb:block=1" \
  -c:v libx264 -crf 18 -preset medium \
  -c:a copy \
  OUTPUT.mp4
```

**Filter breakdown:**
| Component | Description |
|-----------|-------------|
| `-flags2 +export_mvs` | Enable motion vector export during decoding |
| `mv=pf` | Forward MVs from P-frames (green arrows) |
| `mv=bf` | Forward MVs from B-frames (blue arrows) |
| `mv=bb` | Backward MVs from B-frames (red arrows) |
| `block=1` | Draw macroblock boundaries |

**Sample frame extraction:**
```bash
ffmpeg -flags2 +export_mvs \
  -i INPUT.mp4 \
  -vf "codecview=mv=pf+bf+bb:block=1,select='between(n,100,105)'" \
  -vsync 0 \
  OUTPUT_%03d.png
```

### 3.3 Task 3: Rotating Rectangle

**Full command:**
```bash
ffmpeg -y \
  -i INPUT.mp4 \
  -filter_complex "
    color=c=red:s=200x100:d=DURATION:r=60[rect];
    [rect]format=rgba,colorchannelmixer=aa=0.7[rect_alpha];
    [rect_alpha]rotate=a=2*PI*t/5:c=none:ow=300:oh=300[rotated];
    [0:v][rotated]overlay=x=(W-w)/2:y=(H-h)/2:shortest=1[out]
  " \
  -map "[out]" -map 0:a \
  -c:v libx264 -crf 18 -preset medium \
  -c:a copy \
  OUTPUT.mp4
```

**Filter graph breakdown:**

```
[color] ──► [format=rgba] ──► [colorchannelmixer] ──► [rotate] ──┐
                                                                  │
[0:v] (input) ─────────────────────────────────────► [overlay] ◄─┘
                                                          │
                                                          ▼
                                                       [out]
```

| Filter | Purpose |
|--------|---------|
| `color=c=red:s=200x100` | Generate red rectangle 200x100 |
| `format=rgba` | Convert to RGBA for transparency |
| `colorchannelmixer=aa=0.7` | Set alpha to 70% opacity |
| `rotate=a=2*PI*t/5` | Rotate based on time (5 sec/revolution) |
| `c=none` | Transparent background for rotation |
| `ow=300:oh=300` | Output canvas size (accommodate rotation) |
| `overlay` | Composite rotated rectangle on video |

---

## 4. Data Flow

### 4.1 Task 1 Data Flow

```
INPUT.mp4
    │
    ├──► ffprobe (JSON) ──► metadata.json
    │
    └──► ffprobe (frames) ──► Python analysis ──► gop_analysis.json
                                              └──► frame_types.csv
                                              └──► summary_report.txt
```

### 4.2 Task 2 Data Flow

```
INPUT.mp4
    │
    └──► FFmpeg decode ──► export_mvs ──► codecview filter ──► encode ──► mv_visualization.mp4
                                                            └──► sample_frames/
```

### 4.3 Task 3 Data Flow

```
INPUT.mp4 ─────────────────────────────────┐
                                           │
[color] ──► [rotate] ──► [overlay] ◄───────┘
                              │
                              └──► encode ──► rotating_rect.mp4
```

---

## 5. Error Handling Strategy

1. **FFmpeg/ffprobe not found**: Check PATH, provide clear error message
2. **Input file missing**: Validate existence before processing
3. **Output directory creation**: Auto-create with `os.makedirs(exist_ok=True)`
4. **FFmpeg command failure**: Capture stderr, log error, raise exception
5. **Invalid video format**: Validate input is decodable before processing

---

## 6. Testing Strategy

### Unit Testing
- Mock subprocess calls for FFmpeg commands
- Test JSON parsing with sample data
- Test filter string generation

### Integration Testing
- Run full pipeline on short test video
- Verify all output files created
- Check output video playability

### Manual Verification
1. **Task 1**: Review JSON for correct metadata
2. **Task 2**: Open video, verify arrows/grid visible
3. **Task 3**: Open video, verify rectangle rotates smoothly

---

## 7. Implementation Order

1. **config.py** - Establish paths and constants
2. **utils.py** - Common helper functions
3. **task1_info_extractor.py** - Basic metadata extraction
4. **task1_gop_analyzer.py** - Frame analysis
5. **task2_mv_visualizer.py** - MV visualization
6. **task3_rotating_rect.py** - Rectangle overlay
7. **main.py** - Integration and CLI
8. **README.md** - Documentation with results

---

## 8. Task Tracking

Progress tracked in `docs/TASKS.md`:
- Tasks marked with `[x]` when complete
- Progress table updated after each phase
- Final checklist verification before completion
