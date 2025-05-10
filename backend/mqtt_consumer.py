import paho.mqtt.client as mqtt
import json
import requests

def on_message(client, userdata, msg):
    payload = json.loads(msg.payload)
    try:
        requests.post("http://backend:8000/data", json=payload)
    except Exception as e:
        print(f"Failed to send data: {e}")

client = mqtt.Client()
client.connect("mosquitto", 1883)
client.subscribe("application/+/device/+/event/up")
client.on_message = on_message
client.loop_forever()