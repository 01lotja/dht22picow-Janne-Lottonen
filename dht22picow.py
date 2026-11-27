#ota tarvittavat kirjastot
import network
import time
import socket
from main import Pin, led
from umqtt.simple import MQTTClient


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

#Luo HTTP serveri/osoite
addr = socket.getaddrinfo("0.0.0.0", 80)[0][-1]
server = socket.socket()
server.bind(addr)
server.listen(1)

#Tulosta tieto kun HTTP palvelu toimii
print("HTTP palvelun toimii")

#Luo sääntö LED käyttöön
while True:
    conn, addr = server.accept()
    request = conn.recv(1024).decode()
    print("Yhteys muodostettu osoitteesta:", addr)

    if "GET /led/on" in request:
        led.on()

    elif "GET /led/off" in request:
        led.off()

    html = """
<html>
 <body>
    <h1>Pico W</h1>
    <p>IP address: """ + ip + """</p>
    <p><a href="/led/on"><button>LED ON</button></a></p>
    <p><a href="/led/off"><button>LED OFF</button></a></p>
 </body>
</html>
"""
    conn.send("HTTP/1.1 200 OK\r\n")
    conn.send("Content-Type: text/html\r\n\r\n")
    conn.send(html)

    conn.close()
