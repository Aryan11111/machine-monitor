from sensor import Sensor

sensors = [
    Sensor("temperature", "°C", 20.0, 90.0),
    Sensor("pressure", "bar", 1.0, 8.0),
    Sensor("flow", "L/min", 10.0, 50.0)
]

temperature_readings = [72.5, 74.0, 91.2, 68.3, 15.0, 88.9]
pressure_readings = [4.0, 4.5, 8.5, 0.8, 5.0]
flow_readings = [20.0, 25.0, 30.0, 35.0, 40.0, 45.0]

# Step 1: put each list into its sensor
all_readings = [temperature_readings, pressure_readings, flow_readings]
for s, readings in zip(sensors, all_readings):
    for r in readings:
        s.add_reading(r)

# Step 2: ask for one new reading per sensor
for s in sensors:
    try:
        value = float(input(f"New {s.name} reading ({s.unit}): "))
        s.add_reading(value)
    except ValueError:
        print("Invalid input. Please enter a valid number.")

# Step 3: print the results
for s in sensors:
    high, low, ok, bad = s.count_statuses()
    print(f"{s.name} ({s.unit}): HIGH={high}, LOW={low}, OK={ok}, BAD={bad}")