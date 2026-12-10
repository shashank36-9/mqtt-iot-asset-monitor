# MQTT IoT Asset and Energy Monitor

**Status: starter MVP — simulator and validation tests included.**

This repository is a local educational prototype. It publishes simulated device telemetry over MQTT and provides the starting point for validation, storage, offline detection, alerts, and a dashboard.

## Run simulator

Start an MQTT broker on localhost, then:

```bash
pip install -r requirements.txt
python simulator/publish_simulated_devices.py
pytest
```

Do not connect mains-voltage hardware. Add a consumer, SQLite storage, last-seen tracking, TLS/authentication discussion, and screenshots before using it as a finished project.
