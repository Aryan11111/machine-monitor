import random
import time
from sensor import Sensor
from datetime import datetime

def simulated_reading(low, high):
    middle = (low + high) / 2
    spread = (high - low) / 4
    value = random.gauss(middle, spread)
    if random.random() < 0.05:
        return random.choice(["ERR", None, float("nan")])
    return round(value, 1)

if __name__ == "__main__":
    temp = Sensor("temperature", "°C", 20.0, 90.0)
    for i in range(10) :
        value = simulated_reading(temp.low, temp.high)
        temp.add_reading(value)
        print(datetime.now().strftime("%H:%M:%S"), value)
        time.sleep(1)
    # about 5% expected, so well under 15%