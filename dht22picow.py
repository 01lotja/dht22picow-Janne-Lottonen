#ota tarvittavat kirjastot
import network
import time
import socket
import dht
import machine

from machine import Pin
led = Pin("LED", Pin.OUT)
from umqtt.simple import MQTTClient

#Aseta pyydetty sensori
sensor = dht.DHT22(machine.Pin(21))

#Wlan nimi ja salasana
SSID = "Galaxy S25 0AB0"
PASSWORD = "Maisansalo12"

#Yhdistä Wi-Fi-verkkoon
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(SSID, PASSWORD)

#Näytä yhdistämisen tila ja odota, että yhteys muodostuu
print("Yhdistetään Wi-Fi-verkkoon...")
while not wlan.isconnected():
    time.sleep(1)

#Kun yhteys on muodostettu, näytä IP-osoite
ip = wlan.ifconfig()[0]
print("Wi-Fi-yhteys muodostettu. IP-osoite:", ip)

BROKER = "iot.research.hamk.fi"

client = MQTTClient(
    b"picow",
    BROKER,
    keepalive=60
)

#Yhdistä MQTT brokeriin
client.connect()
print("Yhdistetty MQTT brokeriin")

#Luo HTTP serveri/osoite
addr = socket.getaddrinfo("0.0.0.0", 80)[0][-1]
server = socket.socket()
server.bind(addr)
server.listen(1)


#Tulosta tieto kun HTTP palvelu toimii
print("HTTP palvelun toimii")

#Luo sääntö silmukka, joka tarkistaa lämpötilan ja kosteuden muutokset ja lähettää ne MQTT:lle
while True:
    conn, addr = server.accept()
    request = conn.recv(1024).decode()
   # data = conn.recv(1024)
    #print(data)
    #request = data.decode()
    print("Yhteys muodostettu osoitteesta:", addr)


    if "GET /led/on" in request:

#Led päälle ja mittaa lämpötila ja kosteus
        led.on()
        sensor.measure()

        temperature = sensor.temperature()
        humidity = sensor.humidity()

#Tulostaa tämän hetkiset tiedot
        print("Lämpötila:", temperature, "°C, Kosteus:", humidity, "%")

#Lähetä tiedot MQTT brokerille
        client.publish(
            b"HAMK/Fo/DHT22/2605748/lampotila",
            ("Lämpötila: " + str(temperature)).encode()
        )

        client.publish(
            b"HAMK/Fo/DHT22/2605748/kosteus",
            ("Kosteus: " + str(humidity)).encode()
        )

        time.sleep(1)

        led.off()

    html = """
<html>
 <body>
    <h1>Pico W</h1>
    <p>IP address: """ + ip + """</p>
    <p><a href="/led/on"><button>LÄHETÄ TIEDOT</button></a></p>
 </body>
</html>
"""
    conn.send("HTTP/1.1 200 OK\r\n")
    conn.send("Content-Type: text/html\r\n\r\n")
    conn.send(html)

    conn.close()

