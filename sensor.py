import math

def is_valid(v):
    if isinstance(v, bool):
        return False
    if not isinstance(v, (int, float)):
        return False
    if math.isnan(v):
         return False
    return True



class Sensor :
    def __init__(self, name, unit, low, high):
        self.name = name
        self.unit = unit
        self.low = low
        self.high = high
        self.readings = []

    def add_reading(self, value):
        self.readings.append(value)

    def classify(self, value):
        if value > self.high:
            return "HIGH"
        elif value < self.low:
            return "LOW"
        return "OK" 

    def count_statuses(self):
        high_count = 0
        low_count = 0
        ok_count = 0
        bad_count = 0

        for v in self.readings:
            if not is_valid(v):
                bad_count += 1
                continue
            try:
                status = self.classify(v)
            except TypeError:
                bad_count += 1
                continue
            if status == "HIGH":
                high_count += 1
            elif status == "LOW":
                low_count += 1 
            else:
                ok_count += 1
        return high_count, low_count, ok_count, bad_count

    def average(self):
        valid_readings = [v for v in self.readings if is_valid(v)]
        if len(valid_readings) == 0:
            return None
        return sum(valid_readings) / len(valid_readings)
    


