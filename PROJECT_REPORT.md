# Smart Traffic Light Management System — Project Report

## Abstract
This project demonstrates an AI-assisted traffic-monitoring workflow using YOLOv8 and OpenCV. It processes a traffic video, detects supported vehicle classes, assigns detections to equal-width vertical image regions (lanes), estimates recent lane demand, and simulates adaptive green-signal durations. An annotated MP4 and a JSON signal-transition log can be exported.

## Problem statement
Fixed-time traffic signals do not respond to changing vehicle demand. This prototype explores a video-based approach in which observed vehicle detections inform a simple adaptive signal-timing simulation.

## Objectives
- Detect cars, motorcycles, buses and trucks in a video stream.
- Assign each detection to one of a configurable number of image lanes.
- Maintain per-frame, rolling-history and cumulative detection statistics.
- Calculate green duration within configurable minimum and maximum bounds.
- Visualize detections, lane regions and signal states, and export results.

## Tools and technologies
- Python — application logic and command-line interface.
- Ultralytics YOLOv8 — object detection.
- OpenCV — video input/output, drawing and preview.
- NumPy — image-array operations.
- `unittest` — unit tests for lane assignment and signal-controller logic.

## System workflow
1. Read the input video and obtain frame dimensions and source frame rate.
2. Load the configured YOLO model weights.
3. Run inference on each frame and retain supported vehicle classes.
4. Calculate each bounding box centre and map its horizontal coordinate to an equal-width lane region.
5. Update current-frame counts, cumulative detections and a rolling history.
6. Use smoothed lane demand to calculate a green duration, bounded by the configured minimum and maximum.
7. Draw bounding boxes, lane labels, signal states and processing statistics.
8. Write the annotated video and, when enabled, signal-transition records as JSON.

## Adaptive timing logic
The implementation uses the following rule:

`green_seconds = clamp(BASE_GREEN + smoothed_detections / VEHICLES_PER_EXTRA_SECOND, MIN_GREEN, MAX_GREEN)`

The current defaults are documented in `traffic_system.py` and `README.md`. The controller cycles through lanes and includes a yellow transition. These values are simulation parameters, not validated traffic-engineering timings.

## Sample run and observed output
The supplied sample input is `traffic.mp4`. The operator reported cumulative detection totals from a local run:

| Image lane | Cumulative detections reported |
|---|---:|
| Lane 1 | 6 |
| Lane 2 | 41 |
| Lane 3 | 6 |
| Lane 4 | 0 |
| **Total** | **53** |

These are detection events accumulated across video frames, not unique vehicle counts. A vehicle visible in multiple frames may contribute multiple events. Lane 4 having zero events should be interpreted against the sample video's camera view and lane-region boundaries; it does not prove that the lane is empty in the real world.

## Testing
Run the included unit tests from the project root:

```powershell
python -m unittest discover -s tests -v
```

The tests cover horizontal lane assignment, coordinate clamping, invalid lane counts, green-time bounds and signal progression using supplied simulation time. They do not measure real-world detection accuracy or validate a physical traffic controller.

## Limitations
- Lanes are equal-width vertical image regions, not calibrated road lanes or polygonal regions of interest.
- There is no object tracker or unique-vehicle de-duplication; totals are detection events.
- The prototype does not model pedestrians, emergency vehicles, conflicting turning movements, crosswalks, inter-green clearance engineering or sensor failures.
- The sample has not been evaluated against a labelled benchmark; no precision, recall or mAP claim is made.
- Timing parameters are illustrative and require traffic-engineering review before any real-world use.

## Future scope
1. Calibrate polygonal lane regions for a fixed camera.
2. Integrate multi-object tracking and count vehicles once at a defined counting line.
3. Add pedestrian and emergency-vehicle handling with safe priority rules.
4. Add an all-red clearance phase and configurable phase plans.
5. Evaluate on annotated datasets and report precision, recall, throughput and waiting-time metrics.
6. Build a dashboard for historical analytics and operator monitoring.

## Safety and deployment note
This is an academic demonstration only. Do not connect it directly to public-road signal hardware. A real deployment would require validated sensing, fail-safe control, cybersecurity, hardware-in-the-loop testing, traffic-engineering approval and authorization from the relevant road authority.
