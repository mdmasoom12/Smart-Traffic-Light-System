# 🚦 Smart Traffic Light Management System

An AI-powered traffic monitoring and adaptive signal management prototype built using **Python, YOLOv8, ByteTrack, and OpenCV**.

The system detects and tracks vehicles, analyzes lane-wise traffic demand, and demonstrates adaptive green signal timing. It also generates traffic analytics, graphs, and CSV reports.

## ✨ Key Features

- **Vehicle Detection:** Detects cars, motorcycles, buses, and trucks using YOLOv8.
- **Vehicle Tracking:** Uses ByteTrack to track vehicles across video frames.
- **Unique Vehicle Counting:** Counts tracked vehicles without repeatedly counting the same tracking ID.
- **Lane-wise Analysis:** Divides the video frame into configurable lanes and calculates vehicle statistics.
- **Adaptive Traffic Signals:** Adjusts green signal duration according to estimated traffic demand.
- **Real-time Visualization:** Displays vehicle detection boxes, tracking IDs, lane boundaries, and signal states.
- **Traffic Analytics:** Generates graphs and CSV reports for traffic analysis.
- **Data Export:** Saves processed videos, JSON logs, and traffic summaries.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| YOLOv8 | Vehicle detection |
| ByteTrack | Object tracking |
| OpenCV | Video processing |
| NumPy | Numerical operations |
| Matplotlib | Graph generation |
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

### 2. Open the project folder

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

Before running, place your input traffic video and YOLOv8 model weights (`yolov8n.pt`) in the project folder.

### Run vehicle detection and tracking

```bash
python traffic_system.py traffic.mp4
```

### Run without the preview window

```bash
python traffic_system.py traffic.mp4 --no-show
```

### Run traffic analytics

After the traffic processing is complete, run:

```bash
python traffic_analysis.py
```

## 📊 Analytics and Reports

The analytics module generates four graphs:

### 1. Lane-wise Traffic Density

Shows the number of unique tracked vehicles detected in each lane.

![Lane Traffic Density](traffic_reports/lane_traffic_density.png)

### 2. Green Signal Timing

Displays the average logged green signal duration for each lane.

![Green Signal Timing](traffic_reports/green_signal_timing.png)

### 3. Signal Cycle Analysis

Shows the number of recorded signal cycles per lane.

![Signal Cycle Analysis](traffic_reports/signal_cycle_analysis.png)

### 4. Traffic Density vs Green Signal Time

Visualizes the relationship between the vehicle-count indicator and average logged green signal duration.

![Density vs Green Time](traffic_reports/density_vs_green_time.png)

**Generated reports:**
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

*Results depend on the input video, detection settings, and tracking performance.*

## 🧠 Adaptive Signal Logic

The system estimates traffic demand using a rolling history of vehicle detections and calculates green signal duration within configured limits.

Default parameters:

| Parameter | Value |
|---|---:|
| Minimum Green Time | 10 seconds |
| Base Green Time | 20 seconds |
| Maximum Green Time | 60 seconds |
| Yellow Signal Duration | 3 seconds |
| Traffic History Window | 30 frames |

These values are configurable in `traffic_system.py`.

## 🧪 Run Tests

```bash
python -m unittest discover -s tests -v
```

## 🚀 Future Improvements

- Road-specific lane detection and region-of-interest mapping.
- Improved traffic density estimation.
- Pedestrian crossing detection.
- Emergency vehicle priority.
- Web-based traffic monitoring dashboard.
- Testing with larger and more diverse traffic datasets.

## ⚠️ Limitations

This project is an educational computer-vision prototype and is not certified for controlling real-world traffic signals.

The current lane assignment divides video frames into equal vertical regions. Real-world deployment would require road-specific calibration, pedestrian and emergency handling, fail-safe hardware, and approval from relevant authorities.

## 👨‍💻 Author

**Md Masoom**

GitHub: [mdmasoom12](https://github.com/mdmasoom12)

## 📄 License

This project is available under the license included in this repository.