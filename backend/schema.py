REQUIRED={"device_id","timestamp","temperature_c","humidity_pct","voltage_v","current_a","energy_wh","rssi_dbm","firmware_version"}
def valid(m):
    return REQUIRED.issubset(m) and 0<=m["humidity_pct"]<=100 and 0<m["voltage_v"]<60 and m["current_a"]>=0
