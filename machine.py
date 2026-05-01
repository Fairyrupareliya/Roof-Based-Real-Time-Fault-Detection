import paho.mqtt.client as mqtt
import time
import random
import json

BROKER = "broker.hivemq.com"
TOPIC_BASE = "rohan_project_2024/machine1/"

def on_message(client, userdata, msg):
    payload = json.loads(msg.payload)
    if payload.get("action") == "STOP":
        print("\n[!!!] EMERGENCY SHUTDOWN BY ROOF NODE")
        exit()

client = mqtt.Client()
client.connect(BROKER, 1883)
client.subscribe(TOPIC_BASE + "cmd")
client.on_message = on_message
client.loop_start()

try:
    while True:
        # Generate random data
        vibration = random.uniform(10, 90) 
        client.publish(TOPIC_BASE + "vibration", json.dumps({"vibration": vibration, "ts": time.time()}))
        print(f"Machine sending: {vibration:.2f} Hz", end="\r")
        time.sleep(1)
except KeyboardInterrupt:
    client.disconnect()