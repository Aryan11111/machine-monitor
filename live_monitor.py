import time
import os
from db import connect, save_reading
from datetime import datetime
from sensor import Sensor, is_valid
from simulator import simulated_reading

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "readings.db")
conn = connect(DATA_FILE)

sensors = [
    Sensor("temperature", "°C", 20.0, 90.0),
    Sensor("pressure", "bar", 1.0, 8.0),
    Sensor("flow", "L/min", 10.0, 50.0),
]

for cycle in range(10):
    now = datetime.now().strftime("%H:%M:%S")
    for s in sensors:
        value = simulated_reading(s.low, s.high)
        s.add_reading(value)
        status = s.classify(value) if is_valid(value) else "BAD"
        save_reading(conn, now, s.name, value if is_valid(value) else None, status)
            
        if status in ("HIGH", "LOW"):
            print(f"{now} ALARM: {s.name} {status} ({value} {s.unit})")
        else:
            print(f"{now} {s.name} {value} {status}")
    time.sleep(1)

for s in sensors:
    high, low, ok, bad = s.count_statuses()
    print(f"{s.name}: HIGH={high}, LOW={low}, OK={ok}, BAD={bad}")