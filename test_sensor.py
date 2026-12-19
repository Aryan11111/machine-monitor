import pytest 
from sensor import Sensor, is_valid

def make_temp():
    return Sensor("temperature", "°C", 20.0, 90.0)

def test_classify_high():
    assert make_temp().classify(91.0) == "HIGH"

def test_classify_boundaries_are_ok():
    s = make_temp()
    assert s.classify(90.0) == "OK"
    assert s.classify(20.0) == "OK"

def test_count_statuses_with_bad_values():
    s = make_temp()
    for r in [72.5, "ERR", 91.2, 15.0, None, 80.0]:
        s.add_reading(r)
    assert s.count_statuses() == (1, 1, 2, 2)  # HIGH=1, LOW=1, OK=2, BAD=2

def test_average_of_empty_sensor_is_none():
    assert make_temp().average() is None

def test_is_valid():
    assert is_valid(10.0) is True
    assert is_valid(float("nan")) is False
    assert is_valid(None) is False
    assert is_valid("ERR") is False
    assert is_valid(True) is False

def test_average_ignores_bad_values():
    s = make_temp()
    for r in [72.5, "ERR", 91.2, 15.0, None, 80.0]:
        s.add_reading(r)
    assert s.average() == pytest.approx(64.675)

def test_all_bad_readings():
    s = make_temp()
    for r in ["ERR", None, float("nan")]:
        s.add_reading(r)
    assert s.count_statuses() == (0, 0, 0, 3)