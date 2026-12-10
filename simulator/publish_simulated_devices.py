import json,time,random,argparse
from datetime import datetime, timezone
import paho.mqtt.client as mqtt

p=argparse.ArgumentParser(); p.add_argument("--broker",default="localhost"); p.add_argument("--count",type=int,default=5); a=p.parse_args()
client=mqtt.Client(mqtt.CallbackAPIVersion.VERSION2); client.connect(a.broker,1883,60); client.loop_start()
try:
    while True:
        for i in range(a.count):
            msg={"device_id":f"site-{i+1:02d}-power-node","timestamp":datetime.now(timezone.utc).isoformat(),"temperature_c":round(random.gauss(31,2),2),"humidity_pct":round(random.uniform(35,70),2),"voltage_v":round(random.gauss(12.1,.15),2),"current_a":round(random.uniform(.5,2.5),2),"energy_wh":round(random.uniform(1,20),2),"rssi_dbm":random.randint(-85,-55),"firmware_version":"0.1.0"}
            client.publish(f"vi-lab/devices/{msg['device_id']}/telemetry",json.dumps(msg),qos=1)
        time.sleep(5)
finally: client.loop_stop(); client.disconnect()
