import csv
import sys

LEAK_FLOW = 0.5      # litres per minute
LEAK_READINGS = 4    # readings in a row above LEAK_FLOW = possible leak
LOW_BATTERY = 20     # percent


def load_readings(path):
    readings = []
    with open(path) as f:
        for row in csv.DictReader(f):
            readings.append({
                "meter_id": row["meter_id"],
                "litres": float(row["litres"]),
                "flow": float(row["flow"]),
                "battery": int(row["battery"]),
            })
    return readings


def total_usage(readings):
    usage = {}
    for r in readings:
        usage[r["meter_id"]] = usage.get(r["meter_id"], 0) + r["litres"]
    return usage


def find_leaks(readings):
    leaks = []
    streak = {}
    for r in readings:
        if r["flow"] >= LEAK_FLOW:
            streak[r["meter_id"]] = streak.get(r["meter_id"], 0) + 1
        else:
            streak[r["meter_id"]] = 0
        if streak[r["meter_id"]] == LEAK_READINGS:
            leaks.append(r["meter_id"])
    return leaks


def low_battery(readings):
    latest = {}
    for r in readings:
        latest[r["meter_id"]] = r["battery"]
    return [m for m, b in latest.items() if b < LOW_BATTERY]


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "readings.csv"
    readings = load_readings(path)
    print("Usage (litres):", total_usage(readings))
    print("Possible leaks:", find_leaks(readings))
    print("Low battery:", low_battery(readings))
