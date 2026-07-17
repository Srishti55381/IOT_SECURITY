import paho.mqtt.client as mqtt


client=mqtt.Client()

client.connect(
"test.mosquitto.org",
1883
)


def send(data):

    client.publish(
    "iot/data",
    data
    )

    print(
    "Sent"
    )
