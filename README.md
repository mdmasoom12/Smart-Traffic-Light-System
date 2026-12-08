# Smart Traffic Light Management System

An AI-assisted traffic monitoring prototype built with **Python, YOLOv8 and OpenCV**. It detects vehicles in a traffic video, groups detections into configurable vertical lanes, estimates lane demand, and demonstrates adaptive green-signal timing.

> **Important:** This is an educational/computer-vision prototype. It is not certified for controlling real traffic signals. Real-world deployment requires road-specific calibration, vehicle tracking, pedestrian/emergency handling, fail-safe hardware, and approval from relevant authorities.

## Features

- **Vehicle detection:** YOLOv8 detects cars, motorcycles, buses and trucks.
- **Lane-wise counting:** Assigns each detected vehicle to one of the configured vertical regions.
- **Adaptive timing:** Estimates demand from a rolling history and adjusts green duration within configurable minimum/maximum limits.
- **Visual monitoring:** Draws detection boxes, lane boundaries, signal states, counts and processing FPS.
- **Exports:** Saves an annotated MP4 and a JSON log of signal-phase changes.
- **Configurable inference:** Supports custom model weights, confidence threshold, IoU threshold and lane count.
- **Repeatable video simulation:** Signal timing follows the input video's timeline rather than how quickly the computer processes frames.

## Project structure

```text
Smart-Traffic-Light-System-main/
├── traffic_system.py                 # Main detection and signal-control pipeline
├── yolov8n.pt                        # YOLOv8 nano model weights
├── traffic.mp4                       # Included sample input video
├── output_traffic.mp4                # Included sample annotated output
├── output_traffic_signal_log.json    # Included sample signal log
├── requirements.txt                  # Python dependencies
├── README.md                          # Setup and usage guide
├── PROJECT_REPORT.md                  # Detailed academic project report
├── PRESENTATION_OUTLINE.md            # Suggested B.Tech presentation structure
├── tests/                              # Unit tests
└── LICENSE
```

## Setup (Windows / VS Code)

Use Python 3.10 or newer.

1. Extract the ZIP and open the extracted project folder in VS Code.
2. Open the VS Code terminal (`Terminal` → `New Terminal`).
3. Create and activate a virtual environment:

   ```powershell
   py -3.10 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in that terminal, then activate again.

4. Install dependencies:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

## Run the project

Use the included sample video:

```powershell
python traffic_system.py traffic.mp4
```

The program opens a preview window. Press **Q** to stop early. When processing finishes, the annotated video and signal log are written to the project directory.

For a headless run (no preview window):

```powershell
python traffic_system.py traffic.mp4 --no-show
```

### Optional settings

```powershell
python traffic_system.py traffic.mp4 --output results/demo.mp4 --weights yolov8n.pt --confidence 0.35 --iou 0.45 --lanes 4 --no-show
```

| Argument | Default | Description |
|---|---:|---|
| `video` | Required | Input video path |
| `--output` | `output_traffic.mp4` | Annotated output video path |
| `--weights` | `yolov8n.pt` | YOLO model weights path |
| `--confidence` | `0.35` | Detection confidence threshold (0–1) |
| `--iou` | `0.45` | Non-maximum suppression IoU threshold (0–1) |
| `--lanes` | `4` | Number of vertical lane regions |
| `--no-show` | Off | Disable preview window |
| `--no-log` | Off | Disable JSON signal log export |

## Adaptive signal logic

The controller calculates green duration from the smoothed detection count for the next lane:

```text
green_time = clamp(BASE_GREEN + smoothed_vehicle_count / VEHICLES_PER_EXTRA_SECOND,
                   MIN_GREEN, MAX_GREEN)
```

Current defaults in `traffic_system.py`:

| Parameter | Default | Meaning |
|---|---:|---|
| `MIN_GREEN` | 10 seconds | Minimum green duration |
| `MAX_GREEN` | 60 seconds | Maximum green duration |
| `BASE_GREEN` | 20 seconds | Base green duration |
| `VEHICLES_PER_EXTRA_SECOND` | 2 | Detections needed for one additional second |
| `YELLOW_DURATION` | 3 seconds | Yellow transition duration |
| History window | 30 frames | Frames used to smooth lane demand |

The timing values are prototype parameters and should be calibrated for a real intersection. The current lane assignment is based on the horizontal centre of each detection and divides the image into equal-width vertical regions; it does not understand actual road geometry or vehicle direction.

## Output files

- `output_traffic.mp4` — annotated video.
- `output_traffic_signal_log.json` — JSON records containing the lane receiving green, calculated green duration, smoothed detection count and video-timeline timestamp.

**Counting note:** The total shown is the sum of detections across processed frames. It is not a count of unique vehicles because this version does not include object tracking or de-duplication.

## Troubleshooting

- **`No module named ultralytics` / `cv2`:** Activate `.venv` and run `pip install -r requirements.txt`.
- **Cannot open video:** Check the input path and confirm the video file is supported by your OpenCV installation.
- **Cannot create output video:** Ensure the output folder is writable and the output path ends in `.mp4`.
- **Model weights not found:** Keep `yolov8n.pt` in the project folder or pass the correct path with `--weights`.
- **PowerShell activation blocked:** Use the process-scoped execution-policy command in the setup instructions; it does not change the machine-wide policy.

## Limitations and future improvements

- Configure polygon/ROI-based lanes to match real road layouts.
- Add object tracking so a vehicle is counted once as it moves through the scene.
- Add pedestrian crossings, emergency-vehicle priority and safe all-red clearance intervals.
- Evaluate detection and timing performance on diverse, labelled traffic datasets.
- Add a dashboard and persistent analytics for monitoring multiple intersections.

## Academic documentation

- `PROJECT_REPORT.md` contains the problem statement, objectives, workflow, observed sample-run counts, testing scope, limitations and future scope.
- `PRESENTATION_OUTLINE.md` provides a presentation structure. Fill in only verified student/institute details and measured results.

## Run unit tests

```powershell
python -m unittest discover -s tests -v
```

## License

See the included `LICENSE` file.
