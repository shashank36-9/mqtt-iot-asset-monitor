import json
import sys
from pathlib import Path
import paho.mqtt.client as mqtt

sys.path.insert(0, str(Path(__file__).parent))
from schema import valid
from alerts import alerts
from database import initialise, insert

BROKER = "localhost"
TOPIC = "vi-lab/devices/+/telemetry"

def on_connect(client, userdata, flags, reason_code, properties):
    print(f"Connected to MQTT broker: {reason_code}")
    client.subscribe(TOPIC, qos=1)

def on_message(client, userdata, message):
    try:
        payload = json.loads(message.payload.decode("utf-8"))
        if not valid(payload):
            print("Rejected invalid payload")
            return
        insert(payload)
        found = alerts(payload)
        suffix = f" alerts={found}" if found else ""
        print(f"Stored {payload['device_id']} at {payload['timestamp']}{suffix}")
    except (json.JSONDecodeError, UnicodeDecodeError, KeyError, TypeError) as exc:
        print(f"Rejected malformed payload: {exc}")

if __name__ == "__main__":
    initialise()
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect(BROKER, 1883, 60)
    print(f"Listening on {TOPIC}")
    try:
        client.loop_forever()
    except KeyboardInterrupt:
        print("Consumer stopped")
        client.disconnect()
