import sys
sys.path.insert(0,"backend")
from schema import valid
from alerts import alerts
def msg(): return {"device_id":"d","timestamp":"t","temperature_c":41,"humidity_pct":50,"voltage_v":11,"current_a":1,"energy_wh":2,"rssi_dbm":-60,"firmware_version":"0.1"}
def test_valid_and_alert(): assert valid(msg()); assert "high_temperature" in alerts(msg())
def test_reject_bad_voltage(): m=msg(); m["voltage_v"]=-1; assert not valid(m)
