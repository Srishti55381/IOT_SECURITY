import paho.mqtt.client as mqtt

def on_message(client, userdata, msg):
    print("Encrypted Message Received:")
    print(msg.payload)

client = mqtt.Client()

client.on_message = on_message

client.connect("test.mosquitto.org", 1883)

client.subscribe("iot/data")

print("Waiting for data...")

client.loop_forever()
