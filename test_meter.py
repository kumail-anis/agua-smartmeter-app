from meter import find_leaks, low_battery, total_usage


def reading(meter_id, litres=0, flow=0, battery=100):
    return {"meter_id": meter_id, "litres": litres, "flow": flow, "battery": battery}


def test_total_usage():
    readings = [reading("AU-001", litres=10), reading("AU-001", litres=5), reading("SG-001", litres=3)]
    assert total_usage(readings) == {"AU-001": 15, "SG-001": 3}


def test_leak_found():
    readings = [reading("AU-001", flow=1.0) for _ in range(4)]
    assert find_leaks(readings) == ["AU-001"]


def test_no_leak_when_flow_stops():
    flows = [1.0, 1.0, 0, 1.0, 1.0]
    readings = [reading("AU-001", flow=f) for f in flows]
    assert find_leaks(readings) == []


def test_low_battery_uses_latest_reading():
    readings = [reading("AU-001", battery=50), reading("AU-001", battery=10)]
    assert low_battery(readings) == ["AU-001"]
