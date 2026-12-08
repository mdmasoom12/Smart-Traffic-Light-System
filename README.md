# 🚦 Smart Traffic Light Management System

An AI-powered traffic monitoring and adaptive signal management system built using **Python, YOLOv8, ByteTrack, and OpenCV**.

This project detects and tracks vehicles, analyzes lane-wise traffic demand, and demonstrates adaptive green signal timing. It also generates traffic analytics, visual graphs, and CSV reports.

## ✨ Key Features

- **Vehicle Detection:** Detects cars, motorcycles, buses, and trucks using YOLOv8.
- **Vehicle Tracking:** Uses ByteTrack to track vehicles across video frames.
- **Unique Vehicle Counting:** Counts unique tracked vehicles using tracking IDs.
- **Lane-wise Analysis:** Divides the video frame into configurable lanes.
- **Adaptive Traffic Signals:** Adjusts green signal duration based on estimated traffic demand.
- **Visual Monitoring:** Displays detection boxes, tracking IDs, lane boundaries, and signal states.
- **Traffic Analytics:** Generates graphs and CSV reports.
- **Data Export:** Saves processed videos, JSON logs, and traffic summaries.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| YOLOv8 | Vehicle detection |
| ByteTrack | Vehicle tracking |
| OpenCV | Video processing |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| CSV & JSON | Data storage and reporting |

## 📁 Project Structure

```text
Smart-Traffic-Light-System/
│
├── traffic_system.py
├── traffic_analysis.py
├── requirements.txt
├── README.md
├── LICENSE
├── PROJECT_REPORT.md
├── PRESENTATION_OUTLINE.md
│
├── tests/
│   └── test_traffic_system.py
│
├── traffic_reports/
│   ├── lane_traffic_density.png
│   ├── green_signal_timing.png
│   ├── signal_cycle_analysis.png
│   ├── density_vs_green_time.png
│   └── traffic_analysis.csv
│
└── traffic_comparison.png
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/mdmasoom12/Smart-Traffic-Light-System.git
```

### 2. Navigate to the project folder

```bash
cd Smart-Traffic-Light-System
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment (Windows PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install lap
```

## ▶️ How to Run

Place your input traffic video (`traffic.mp4`) and YOLOv8 model weights (`yolov8n.pt`) in the project folder.

### Run vehicle detection and tracking

```bash
python traffic_system.py traffic.mp4
```

### Run without the preview window

```bash
python traffic_system.py traffic.mp4 --no-show
```

### Generate traffic analytics

After processing the video, run:

```bash
python traffic_analysis.py
```

## 📊 Analytics and Reports

The project generates the following traffic analytics graphs.

### 1. Lane-wise Traffic Analysis

![Lane Traffic Density](traffic_reports/lane_traffic_density.png)

Shows the number of unique tracked vehicles detected in each lane.

### 2. Green Signal Timing

![Green Signal Timing](traffic_reports/green_signal_timing.png)

Displays the average logged green signal duration for each lane.

### 3. Signal Cycle Analysis

![Signal Cycle Analysis](traffic_reports/signal_cycle_analysis.png)

Shows the number of recorded signal cycles per lane.

### 4. Traffic Density vs Green Signal Time

![Density vs Green Time](traffic_reports/density_vs_green_time.png)

Visualizes the relationship between vehicle-count indicators and average logged green signal duration.

### Generated Reports

- `traffic_analysis.csv`
- `lane_traffic_density.png`
- `green_signal_timing.png`
- `signal_cycle_analysis.png`
- `density_vs_green_time.png`

## 📈 Sample Project Results

One sample run processed 377 video frames and reported:

| Metric | Result |
|---|---:|
| Total Frames Processed | 377 |
| Total Vehicle Detections | 41 |
| Unique Tracked Vehicles | 8 |
| Lane 1 Vehicles | 1 |
| Lane 2 Vehicles | 5 |
| Lane 3 Vehicles | 2 |
| Lane 4 Vehicles | 0 |

*Results may vary depending on the input video and detection settings.*

## 🧠 Adaptive Traffic Signal Logic

The system estimates traffic demand using vehicle detection history and calculates green signal duration within configured limits.

### Default Parameters

| Parameter | Value |
|---|---:|
| Minimum Green Time | 10 seconds |
| Base Green Time | 20 seconds |
| Maximum Green Time | 60 seconds |
| Yellow Signal Duration | 3 seconds |
| Traffic History Window | 30 frames |

These parameters can be configured in `traffic_system.py`.

## 🧪 Run Tests

```bash
python -m unittest discover -s tests -v
```

## 🚀 Future Improvements

- Road-specific lane detection and region mapping.
- Improved traffic density estimation.
- Pedestrian crossing detection.
- Emergency vehicle priority.
- Web-based traffic monitoring dashboard.
- Testing with larger traffic datasets.

## ⚠️ Limitations

This is an educational computer-vision prototype and is not certified for controlling real-world traffic signals.

The current lane assignment uses equal vertical video regions. Real-world deployment would require road-specific calibration, pedestrian and emergency handling, fail-safe hardware, and approval from relevant authorities.

## 👨‍💻 Author

**Md Masoom**

GitHub: [mdmasoom12](https://github.com/mdmasoom12)

## 📄 License

This project is available under the license included in this repository.
