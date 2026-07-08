import paho.mqtt.client as mqtt
import random
import time

# Configuration
BROKER = 'localhost'
PORT = 1883
TOPIC = 'room/temperature'

# Client MQTT
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

# MQTT Connection
client.connect(BROKER, PORT)
print(f"Connecting to broker {BROKER}:{PORT}")
print(f"Start sending temperature to the topic {TOPIC}")

try:
    while True:
        temperature = round(random.uniform(16.0, 48.0), 1)
        client.publish(TOPIC, int(temperature))
        print(f"Message {temperature}")
        time.sleep(3)
except KeyboardInterrupt:
    print('Program disabled')
    client.disconnect()
