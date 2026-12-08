
import json
import csv
from pathlib import Path
import matplotlib.pyplot as plt

# ==========================================
# SMART TRAFFIC LIGHT ANALYTICS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

LOG_FILE = BASE_DIR / "output_traffic_signal_log.json"
SUMMARY_FILE = BASE_DIR / "output_traffic_traffic_summary.json"
REPORT_DIR = BASE_DIR / "traffic_reports"


# ==========================================
# LOAD JSON DATA
# ==========================================

def load_data():

    if not LOG_FILE.exists():
        raise FileNotFoundError(
            f"Signal log not found: {LOG_FILE}"
        )

    with open(LOG_FILE, "r", encoding="utf-8") as file:
        logs = json.load(file)

    summary = {}

    if SUMMARY_FILE.exists():
        with open(SUMMARY_FILE, "r", encoding="utf-8") as file:
            summary = json.load(file)

    if not isinstance(logs, list):
        raise ValueError("Signal log JSON must contain a list.")

    if not isinstance(summary, dict):
        raise ValueError("Traffic summary JSON must contain an object.")

    return logs, summary


# ==========================================
# TRAFFIC DATA ANALYSIS
# ==========================================

def analyze_data(logs, summary):

    lane_data = {}

    lane_summary = summary.get("lane_summary", [])

    # Read signal log
    for entry in logs:

        lane = int(entry["lane"])

        if lane not in lane_data:
            lane_data[lane] = {
                "cycles": 0,
                "density": 0,
                "green_time": 0,
                "unique_vehicles": 0
            }

        data = lane_data[lane]

        data["cycles"] += 1

        unique_count = int(
            entry.get("unique_vehicle_count", 0) or 0
        )

        vehicle_count = int(
            entry.get("vehicle_count", 0) or 0
        )

        data["unique_vehicles"] = max(
            data["unique_vehicles"],
            unique_count,
            vehicle_count
        )

        data["green_time"] += float(
            entry.get("green_seconds", 0) or 0
        )

    # Support dictionary and list formats
    if isinstance(lane_summary, dict):

        summary_items = lane_summary.items()

    elif isinstance(lane_summary, list):

        summary_items = enumerate(
            lane_summary,
            start=1
        )

    else:

        summary_items = []

    # Merge final lane summary
    for lane, details in summary_items:

        if isinstance(details, dict):

            lane_number = int(
                details.get("lane", lane)
            )

            count = details.get(
                "unique_vehicles",
                details.get("unique_vehicle_count", 0)
            )

        else:

            lane_number = int(lane)
            count = details

        if lane_number not in lane_data:

            lane_data[lane_number] = {
                "cycles": 0,
                "density": 0,
                "green_time": 0,
                "unique_vehicles": 0
            }

        lane_data[lane_number]["unique_vehicles"] = max(
            lane_data[lane_number]["unique_vehicles"],
            int(count or 0)
        )

    # Include all four lanes in reports
    for lane in range(1, 5):

        if lane not in lane_data:

            lane_data[lane] = {
                "cycles": 0,
                "density": 0,
                "green_time": 0,
                "unique_vehicles": 0
            }

    # Unique vehicle count as density indicator
    for data in lane_data.values():

        data["density"] = data["unique_vehicles"]

    return lane_data


# ==========================================
# SAVE CSV REPORT
# ==========================================

def save_csv(lane_data):

    REPORT_DIR.mkdir(exist_ok=True)

    csv_path = REPORT_DIR / "traffic_analysis.csv"

    with open(
        csv_path,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Lane",
            "Signal Cycles",
            "Unique Vehicles",
            "Traffic Density Indicator",
            "Average Green Time (Seconds)"
        ])

        for lane, data in sorted(lane_data.items()):

            cycles = data["cycles"]

            average_green = (
                data["green_time"] / cycles
                if cycles > 0 else 0
            )

            writer.writerow([
                lane,
                cycles,
                data["unique_vehicles"],
                data["density"],
                round(average_green, 2)
            ])

    print(f"\n[DONE] CSV report saved: {csv_path}")


# ==========================================
# GENERATE GRAPHS
# ==========================================

def generate_graphs(lane_data):

    REPORT_DIR.mkdir(exist_ok=True)

    lanes = sorted(lane_data.keys())

    densities = [
        lane_data[lane]["density"]
        for lane in lanes
    ]

    green_times = [
        (
            lane_data[lane]["green_time"] /
            lane_data[lane]["cycles"]
            if lane_data[lane]["cycles"] > 0
            else 0
        )
        for lane in lanes
    ]

    cycles = [
        lane_data[lane]["cycles"]
        for lane in lanes
    ]

    # Graph 1: Lane-wise Traffic Density
    plt.figure(figsize=(10, 6))

    bars = plt.bar(lanes, densities)

    plt.title("Lane-wise Traffic Density")
    plt.xlabel("Lane Number")
    plt.ylabel("Unique Vehicles Detected")
    plt.xticks(lanes)

    for bar, value in zip(bars, densities):

        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            str(value),
            ha="center",
            va="bottom"
        )

    plt.tight_layout()

    plt.savefig(
        REPORT_DIR / "lane_traffic_density.png",
        dpi=300
    )

    plt.close()

    # Graph 2: Average Green Signal Timing
    plt.figure(figsize=(10, 6))

    bars = plt.bar(lanes, green_times)

    plt.title("Average Green Signal Timing")
    plt.xlabel("Lane Number")
    plt.ylabel("Green Time (Seconds)")
    plt.xticks(lanes)

    for bar, value in zip(bars, green_times):

        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            f"{value:.1f}",
            ha="center",
            va="bottom"
        )

    plt.tight_layout()

    plt.savefig(
        REPORT_DIR / "green_signal_timing.png",
        dpi=300
    )

    plt.close()

    # Graph 3: Signal Cycle Analysis
    plt.figure(figsize=(10, 6))

    bars = plt.bar(lanes, cycles)

    plt.title("Signal Cycle Analysis")
    plt.xlabel("Lane Number")
    plt.ylabel("Number of Signal Cycles")
    plt.xticks(lanes)

    for bar, value in zip(bars, cycles):

        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            str(value),
            ha="center",
            va="bottom"
        )

    plt.tight_layout()

    plt.savefig(
        REPORT_DIR / "signal_cycle_analysis.png",
        dpi=300
    )

    plt.close()

    # Graph 4: Traffic Density vs Green Time
    plt.figure(figsize=(10, 6))

    plt.scatter(
        densities,
        green_times,
        s=100
    )

    for i, lane in enumerate(lanes):

        plt.annotate(
            f"Lane {lane}",
            (densities[i], green_times[i])
        )

    plt.title("Traffic Density vs Green Signal Time")
    plt.xlabel("Unique Vehicles")
    plt.ylabel("Average Green Time (Seconds)")

    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        REPORT_DIR / "density_vs_green_time.png",
        dpi=300
    )

    plt.close()

    print("[DONE] All four graphs generated successfully!")


# ==========================================
# DISPLAY FINAL REPORT
# ==========================================

def display_report(lane_data):

    print("\nLANE-WISE TRAFFIC ANALYSIS\n")

    total_vehicles = 0

    for lane, data in sorted(lane_data.items()):

        cycles = data["cycles"]

        average_green = (
            data["green_time"] / cycles
            if cycles > 0 else 0
        )

        total_vehicles += data["unique_vehicles"]

        print(
            f"Lane {lane} | "
            f"Cycles: {cycles} | "
            f"Unique Vehicles: {data['unique_vehicles']} | "
            f"Density: {data['density']} | "
            f"Green Time: {average_green:.1f} sec"
        )

    print("------------------------------------------")
    print(f"Total lane-wise vehicle count: {total_vehicles}")


# ==========================================
# MAIN FUNCTION
# ==========================================

def main():

    print("=" * 55)
    print("       SMART TRAFFIC LIGHT ANALYTICS")
    print("=" * 55)

    try:

        logs, summary = load_data()

        lane_data = analyze_data(
            logs,
            summary
        )

        display_report(lane_data)

        save_csv(lane_data)

        generate_graphs(lane_data)

        print("\nReports folder:")
        print(REPORT_DIR)

        print("\nAnalysis completed successfully!")

    except Exception as error:

        print("\n[ERROR]", error)


if __name__ == "__main__":

    main()
