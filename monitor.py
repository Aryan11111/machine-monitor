import os
from sensor import Sensor
from storage import save_readings, load_readings

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data.json")

sensors = [
    Sensor("temperature", "°C", 20.0, 90.0),
    Sensor("pressure", "bar", 1.0, 8.0),
    Sensor("flow", "L/min", 10.0, 50.0)
]

load_readings(sensors, DATA_FILE)

# Step 2: ask for one new reading per sensor
for s in sensors:
    try:
        value = float(input(f"New {s.name} reading ({s.unit}): "))
        s.add_reading(value)
    except ValueError:
        print("Invalid input. Please enter a valid number.")

save_readings(sensors, DATA_FILE)

# Step 3: print the results
for s in sensors:
    high, low, ok, bad = s.count_statuses()
    print(f"{s.name} ({s.unit}): HIGH={high}, LOW={low}, OK={ok}, BAD={bad}")