import math
from simulator import simulated_reading
from sensor import is_valid

def test_simulated_readings_are_valid_numbers_or_known_faults():
    bad = 0
    for _ in range(1000):
        v = simulated_reading(20.0, 90.0)
        if not is_valid(v):
            bad += 1
            assert v is None or v == "ERR" or (isinstance(v, float) and math.isnan(v))
    assert bad < 150      # about 5% expected, so well under 15%