import paho.mqtt.client as mqtt

BROKER = 'localhost'
PORT = 1883
TOPIC = 'room/temperature'

def on_connect(client, userdata, flags, reason_code, props):
    print(f"Connected to Broker, Code: {reason_code}")
    client.subscribe(TOPIC)
    print(f"Listening {TOPIC}")

def on_message(client, userdata, msg):
    payload = int(msg.payload.decode())

    if payload >= int(35.0):
        print("Red")
    elif payload >= int(28.0) and payload <= int(34.0):
        print("Yellow")
    elif payload <= int(27.0):
        print("Green")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT)
client.loop_forever()