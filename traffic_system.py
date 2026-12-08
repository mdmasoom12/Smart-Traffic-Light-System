
"""
SMART TRAFFIC LIGHT MANAGEMENT SYSTEM
YOLOv8 + ByteTrack + OpenCV

Features:
- Vehicle detection and tracking
- Unique vehicle counting
- Lane-wise vehicle statistics
- Adaptive traffic signal control
- Detailed JSON traffic logs
- Processed output video
"""

import cv2
import json
import argparse
from pathlib import Path
from collections import deque

from ultralytics import YOLO


# ---------------- CONFIGURATION ----------------

VEHICLE_CLASSES = {
    2: "car",
    3: "motorcycle",
    5: "bus",
    7: "truck"
}

MIN_GREEN = 10
MAX_GREEN = 60
BASE_GREEN = 20
YELLOW_DURATION = 3

COLORS = {
    "car": (0, 200, 255),
    "motorcycle": (0, 255, 128),
    "bus": (255, 100, 0),
    "truck": (180, 0, 255)
}

SIGNAL_COLORS = {
    "RED": (0, 0, 220),
    "YELLOW": (0, 200, 220),
    "GREEN": (0, 200, 60)
}


# ---------------- LANE MANAGEMENT ----------------

class LaneManager:

    def __init__(self, width, height, lanes=4):

        if lanes < 1:
            raise ValueError("Number of lanes must be positive")

        self.width = width
        self.height = height
        self.num_lanes = lanes
        self.lane_width = width / lanes

        self.counts = [0] * lanes
        self.total_counts = [0] * lanes

        self.history = [
            deque(maxlen=30) for _ in range(lanes)
        ]

        self.unique_vehicle_ids = set()
        self.vehicle_types = {
            i: {} for i in range(lanes)
        }

    def get_lane(self, cx):

        cx = min(max(float(cx), 0), self.width - 1)

        return min(
            int(cx / self.lane_width),
            self.num_lanes - 1
        )

    def reset(self):

        self.counts = [0] * self.num_lanes

    def register(self, cx, track_id, vehicle_type):

        lane = self.get_lane(cx)

        # Current frame occupancy
        self.counts[lane] += 1

        # Count each tracked vehicle only once
        if track_id not in self.unique_vehicle_ids:

            self.unique_vehicle_ids.add(track_id)

            self.total_counts[lane] += 1

            self.vehicle_types[lane][vehicle_type] = (
                self.vehicle_types[lane].get(
                    vehicle_type, 0
                ) + 1
            )

        return lane

    def update_history(self):

        for i, count in enumerate(self.counts):
            self.history[i].append(count)

    def density(self, lane):

        values = self.history[lane]

        if not values:
            return 0

        return sum(values) / len(values)

    def draw(self, frame):

        overlay = frame.copy()

        for i in range(self.num_lanes):

            x1 = int(i * self.lane_width)
            x2 = int((i + 1) * self.lane_width)

            cv2.line(
                frame,
                (x2, 0),
                (x2, self.height),
                (200, 200, 200),
                2
            )

            cv2.putText(
                frame,
                f"Lane {i+1}",
                (x1 + 10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 255),
                2
            )

            cv2.putText(
                frame,
                f"Vehicles: {self.counts[i]}",
                (x1 + 10, 55),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (0, 255, 255),
                1
            )

        cv2.addWeighted(
            overlay, 0.05,
            frame, 0.95, 0,
            frame
        )

        return frame


# ---------------- ADAPTIVE SIGNAL CONTROLLER ----------------

class AdaptiveSignalController:

    def __init__(self, lanes=4):

        self.num_lanes = lanes

        self.current_lane = 0
        self.phase = "GREEN"

        self.phase_start = None
        self.green_duration = BASE_GREEN

        self.signal_log = []

    def compute_green_time(self, density):

        duration = BASE_GREEN + density * 2

        return max(
            MIN_GREEN,
            min(MAX_GREEN, duration)
        )

    def log_signal(self, lane_manager, now):

        density = lane_manager.density(
            self.current_lane
        )

        self.green_duration = self.compute_green_time(
            density
        )

        self.signal_log.append({

            "lane": self.current_lane + 1,

            "green_seconds": round(
                self.green_duration, 2
            ),

            "vehicle_density": round(
                density, 2
            ),

            "vehicle_count": (
                lane_manager.counts[self.current_lane]
            ),

            "unique_vehicle_count": (
                lane_manager.total_counts[self.current_lane]
            ),

            "timestamp": round(now, 2)

        })

    def update(self, lane_manager, now):

        if self.phase_start is None:

            self.phase_start = now

            self.log_signal(
                lane_manager, now
            )

        elapsed = now - self.phase_start

        if (
            self.phase == "GREEN"
            and elapsed >= self.green_duration
        ):

            self.phase = "YELLOW"
            self.phase_start = now

        elif (
            self.phase == "YELLOW"
            and elapsed >= YELLOW_DURATION
        ):

            self.current_lane = (
                self.current_lane + 1
            ) % self.num_lanes

            self.phase = "GREEN"
            self.phase_start = now

            self.log_signal(
                lane_manager, now
            )

        states = {
            i: "RED"
            for i in range(self.num_lanes)
        }

        states[self.current_lane] = self.phase

        duration = (
            YELLOW_DURATION
            if self.phase == "YELLOW"
            else self.green_duration
        )

        remaining = max(
            0,
            duration - (now - self.phase_start)
        )

        return {

            "states": states,

            "remaining": remaining,

            "active_lane": self.current_lane

        }


# ---------------- SIGNAL DISPLAY ----------------

def draw_signal_panel(frame, info, lanes):

    h, w = frame.shape[:2]

    px = max(5, w - 230)
    py = 10

    panel_width = min(225, w - px)

    cv2.rectangle(
        frame,
        (px - 5, py - 5),
        (px + panel_width - 5,
         py + lanes.num_lanes * 65 + 30),
        (15, 15, 15),
        -1
    )

    cv2.putText(
        frame,
        "TRAFFIC SIGNALS",
        (px, py + 20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (255, 255, 255),
        1
    )

    for i in range(lanes.num_lanes):

        y = py + 45 + i * 65

        state = info["states"][i]
        color = SIGNAL_COLORS[state]

        cv2.circle(
            frame,
            (px + 15, y),
            12,
            color,
            -1
        )

        cv2.putText(
            frame,
            f"Lane {i+1}: {state}",
            (px + 35, y + 5),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.4,
            color,
            1
        )

        cv2.putText(
            frame,
            f"Vehicles: {lanes.counts[i]}",
            (px + 35, y + 23),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.35,
            (255, 255, 255),
            1
        )

        if i == info["active_lane"]:

            cv2.putText(
                frame,
                f"{info['remaining']:.1f}s left",
                (px + 35, y + 42),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.35,
                (100, 255, 100),
                1
            )

    return frame


# ---------------- MAIN TRAFFIC SYSTEM ----------------

def run(
    video_path,
    output_path="output_traffic.mp4",
    weights="yolov8n.pt",
    confidence=0.35,
    iou=0.45,
    num_lanes=4,
    show=True
):

    video_path = Path(video_path)
    weights = Path(weights)

    if not video_path.is_file():
        raise FileNotFoundError(
            f"Input video not found: {video_path}"
        )

    if not weights.is_file():
        raise FileNotFoundError(
            f"YOLO weights not found: {weights}"
        )

    if num_lanes < 1:
        raise ValueError("Lanes must be positive")

    if not 0 < confidence <= 1:
        raise ValueError("Confidence must be between 0 and 1")

    if not 0 < iou <= 1:
        raise ValueError("IoU must be between 0 and 1")

    print("[INFO] Loading YOLOv8 model...")

    model = YOLO(str(weights))

    cap = cv2.VideoCapture(str(video_path))

    if not cap.isOpened():
        raise RuntimeError("Cannot open input video")

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    fps = cap.get(cv2.CAP_PROP_FPS)

    if fps <= 0:
        fps = 25

    total_frames = int(
        cap.get(cv2.CAP_PROP_FRAME_COUNT)
    )

    lanes = LaneManager(
        width,
        height,
        num_lanes
    )

    controller = AdaptiveSignalController(
        num_lanes
    )

    output = Path(output_path)

    output.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    writer = cv2.VideoWriter(
        str(output),
        cv2.VideoWriter_fourcc(*"mp4v"),
        fps,
        (width, height)
    )

    if not writer.isOpened():

        cap.release()

        raise RuntimeError(
            "Cannot create output video"
        )

    frame_no = 0
    total_detections = 0

    print("[INFO] Processing traffic video...")
    print("[INFO] ByteTrack tracking enabled")

    try:

        while True:

            ret, frame = cap.read()

            if not ret:
                break

            frame_no += 1

            lanes.reset()

            # YOLOv8 tracking with persistent IDs
            results = model.track(
                frame,
                persist=True,
                tracker="bytetrack.yaml",
                verbose=False,
                conf=confidence,
                iou=iou,
                classes=list(VEHICLE_CLASSES.keys())
            )[0]

            if results.boxes is not None:

                boxes = results.boxes

                ids = boxes.id

                for index, box in enumerate(boxes):

                    cls = int(box.cls[0])

                    if cls not in VEHICLE_CLASSES:
                        continue

                    x1, y1, x2, y2 = map(
                        int,
                        box.xyxy[0].tolist()
                    )

                    label = VEHICLE_CLASSES[cls]
                    color = COLORS[label]

                    cx = (x1 + x2) / 2

                    # Track ID
                    track_id = None

                    if ids is not None:

                        track_id = int(
                            ids[index].item()
                        )

                    if track_id is not None:

                        lane = lanes.register(
                            cx,
                            track_id,
                            label
                        )

                        display_label = (
                            f"{label} ID:{track_id}"
                        )

                    else:

                        # Detection without an ID is not
                        # counted as a unique vehicle.
                        lane = lanes.get_lane(cx)

                        lanes.counts[lane] += 1

                        display_label = (
                            f"{label} ID:untracked"
                        )

                    total_detections += 1

                    cv2.rectangle(
                        frame,
                        (x1, y1),
                        (x2, y2),
                        color,
                        2
                    )

                    cv2.putText(
                        frame,
                        display_label,
                        (x1, max(18, y1 - 5)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.5,
                        color,
                        2
                    )

            lanes.update_history()

            video_time = (
                (frame_no - 1) / fps
            )

            signal_info = controller.update(
                lanes,
                video_time
            )

            frame = lanes.draw(frame)

            frame = draw_signal_panel(
                frame,
                signal_info,
                lanes
            )

            cv2.putText(
                frame,
                f"Unique Vehicles: {len(lanes.unique_vehicle_ids)}",
                (10, height - 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                (0, 255, 255),
                2
            )

            cv2.putText(
                frame,
                f"Total Detections: {total_detections}",
                (10, height - 15),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                (0, 220, 255),
                2
            )

            writer.write(frame)

            if show:

                cv2.imshow(
                    "Smart Traffic Management System",
                    frame
                )

                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break

            if frame_no % 100 == 0:

                percent = (
                    frame_no / total_frames * 100
                    if total_frames > 0 else 0
                )

                print(
                    f"Processed {frame_no}/{total_frames} "
                    f"({percent:.1f}%)"
                )

    finally:

        cap.release()
        writer.release()

        if show:
            cv2.destroyAllWindows()

    # ---------------- SAVE SIGNAL LOG ----------------

    log_file = output.with_name(
        output.stem + "_signal_log.json"
    )

    with open(
        log_file,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            controller.signal_log,
            file,
            indent=4
        )

    # ---------------- SAVE TRAFFIC SUMMARY ----------------

    summary_file = output.with_name(
        output.stem + "_traffic_summary.json"
    )

    summary = {

        "video": str(video_path),

        "total_frames_processed": frame_no,

        "total_detections": total_detections,

        "unique_tracked_vehicles": len(
            lanes.unique_vehicle_ids
        ),

        "lane_summary": [

            {
                "lane": i + 1,

                "unique_vehicles": lanes.total_counts[i],

                "vehicle_types": lanes.vehicle_types[i]

            }

            for i in range(num_lanes)

        ]

    }

    with open(
        summary_file,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            summary,
            file,
            indent=4
        )

    # ---------------- FINAL REPORT ----------------

    print("\n" + "=" * 45)
    print("SMART TRAFFIC SYSTEM REPORT")
    print("=" * 45)

    for i in range(num_lanes):

        print(
            f"Lane {i+1}: "
            f"{lanes.total_counts[i]} unique vehicles"
        )

    print("-" * 45)

    print(
        "Total unique vehicles:",
        len(lanes.unique_vehicle_ids)
    )

    print(
        "Total detections:",
        total_detections
    )

    print("\n[DONE] Video saved:", output.resolve())
    print("[DONE] Signal log saved:", log_file.resolve())

    print(
        "[DONE] Traffic summary saved:",
        summary_file.resolve()
    )


# ---------------- COMMAND LINE ----------------

if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Smart Traffic Light Management System"
    )

    parser.add_argument("video")

    parser.add_argument(
        "--output",
        default="output_traffic.mp4"
    )

    parser.add_argument(
        "--weights",
        default="yolov8n.pt"
    )

    parser.add_argument(
        "--confidence",
        type=float,
        default=0.35
    )

    parser.add_argument(
        "--iou",
        type=float,
        default=0.45
    )

    parser.add_argument(
        "--lanes",
        type=int,
        default=4
    )

    parser.add_argument(
        "--no-show",
        action="store_true"
    )

    args = parser.parse_args()

    run(
        video_path=args.video,
        output_path=args.output,
        weights=args.weights,
        confidence=args.confidence,
        iou=args.iou,
        num_lanes=args.lanes,
        show=not args.no_show
    )
