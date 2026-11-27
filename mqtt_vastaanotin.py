from paho.mqtt import client

BROKER = "iot.research.hamk.fi"
TOPIC1 = "HAMK/Fo/DHT22/2605748/lampotila"
TOPIC2 = "HAMK/Fo/DHT22/2605748/kosteus"

def on_connect(client, userdata, flags, reason_code, properties):
    print("Yhdistetty brokeriin")
    client.subscribe(TOPIC1)
    client.subscribe(TOPIC2)

def on_message(client, userdata, msg):
    print("Aihe:", msg.topic)
    print("Viesti:", msg.payload.decode())

client = client.Client(client.CallbackAPIVersion.VERSION2)

client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, 1883, 60)

client.loop_forever()