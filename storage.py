import json

def save_readings(sensors, filename):
    data = {}
    for s in sensors:
        data[s.name] = s.readings
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)


def load_readings(sensors, filename):
    try:
        with open(filename, "r") as f:
            data = json.load(f)
    except FileNotFoundError:
        return  # If the file doesn't exist, do nothing

    for s in sensors:
        s.readings = data.get(s.name, [])
