import paho.mqtt.client as mqtt
import json

# Public Broker - No installation needed!
BROKER = "broker.hivemq.com" 
# Use a unique ID so your data stays private
TOPIC_BASE = "rohan_project_2024/machine1/" 

THRESHOLD = 70.0

def on_message(client, userdata, msg):
    data = json.loads(msg.payload)
    val = data['vibration']
    print(f"Roof Node Monitoring: {val} Hz")
    
    if val > THRESHOLD:
        print(f"[ALERT] Critical Vibration! Sending STOP.")
        client.publish(TOPIC_BASE + "cmd", json.dumps({"action": "STOP", "ts": data['ts']}))

client = mqtt.Client()
client.connect(BROKER, 1883)
client.subscribe(TOPIC_BASE + "vibration")
client.on_message = on_message

print("Roof Node is LIVE on Public Broker...")
client.loop_forever()