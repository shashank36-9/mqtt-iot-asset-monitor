from pathlib import Path
import sqlite3

DB_PATH = Path("data/telemetry.db")

def connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)

def initialise():
    with connect() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS telemetry (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            device_id TEXT NOT NULL, timestamp TEXT NOT NULL,
            temperature_c REAL, humidity_pct REAL, voltage_v REAL,
            current_a REAL, energy_wh REAL, rssi_dbm INTEGER,
            firmware_version TEXT
        )""")
        con.commit()

def insert(m):
    with connect() as con:
        con.execute("""INSERT INTO telemetry
            (device_id,timestamp,temperature_c,humidity_pct,voltage_v,current_a,energy_wh,rssi_dbm,firmware_version)
            VALUES (?,?,?,?,?,?,?,?,?)""", tuple(m[k] for k in [
                "device_id","timestamp","temperature_c","humidity_pct",
                "voltage_v","current_a","energy_wh","rssi_dbm","firmware_version"]))
        con.commit()
