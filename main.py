# Author: Amrit Raj Biswal
# Roll no: 123CS0155

from umqtt.simple import MQTTClient
from machine import Pin, ADC
import network
import ujson
import time
import dht

# Mosquitto Client-Broker Config
MQTT_BROKER = "test.mosquitto.org"
CLIENT_ID = "mqtt-demo"

# MQTT Topics
DHT_TOPIC = "mqtt-demo/dht"
PIR_TOPIC = "mqtt-demo/pir"
GAS_TOPIC = "mqtt-demo/gas"
LDR_TOPIC = "mqtt-demo/ldr"
LED1_TOPIC = "mqtt-demo/led1"
LED2_TOPIC = "mqtt-demo/led2"

# Wokwi default open network
SSID = "Wokwi-GUEST"
PASSWORD = ""

# Pin Configuration
dht_sensor = dht.DHT22(Pin(33))     
pir_sensor = Pin(32, Pin.IN)        
gas_sensor = ADC(Pin(34))           
ldr_sensor = ADC(Pin(35))           
led1 = Pin(23, Pin.OUT)             
led2 = Pin(22, Pin.OUT)             

# ADC attenuation (only for Sensors that give analog values)
gas_sensor.atten(ADC.ATTN_11DB)
ldr_sensor.atten(ADC.ATTN_11DB)


# WiFi 
def connect_wifi():
    wifi = network.WLAN(network.STA_IF)
    wifi.active(True)
    wifi.connect(SSID, PASSWORD)
    
    while not wifi.isconnected():
        time.sleep(1)
        print("Connecting to WiFi...")
    print("WiFi Connected:", wifi.ifconfig())
    return True

# MQTT Callback
def message_callback(topic, msg):
    try:
        topic_str = topic.decode()
        msg_str = msg.decode().lower()

        print(f"Message received -> {topic_str}: {msg_str}")

        if topic_str == LED1_TOPIC:
            if msg_str == "on":
                led1.value(1)
                print("LED1 ON")
            elif msg_str == "off":
                led1.value(0)
                print("LED1 OFF")
            else:
                print("Unknown LED command")


        elif topic_str == LED2_TOPIC:
            if msg_str == "on":
                led2.value(1)
                print("LED2 ON")
            elif msg_str == "off":
                led2.value(0)
                print("LED2 OFF")
            else:
                print("Unknown LED command")

    except Exception as e:
        print(f"Message Callback Error: {e}")

# MQTT Connection
def connect_mqtt():
    client = MQTTClient(CLIENT_ID, MQTT_BROKER, port=1883)
    client.set_callback(message_callback)
    client.connect()
    client.subscribe(LED1_TOPIC)
    client.subscribe(LED2_TOPIC)
    print(f"Connected to MQTT broker! Subscribed to {LED1_TOPIC} and {LED2_TOPIC}")
    return client

# DHT Reading
def read_and_publish_dht(client):
    try:
        dht_sensor.measure()
        temp = round(dht_sensor.temperature(), 1)
        hum = round(dht_sensor.humidity(), 1)

        payload = ujson.dumps({
            "temperature": temp,
            "humidity": hum,
            "timestamp": time.time()
        })
        client.publish(DHT_TOPIC, payload)
        print(f"Published to {DHT_TOPIC}: {payload}")

    except Exception as e:
        print(f"DHT22 Read/Publish Error: {e}")

# PIR Reading
def read_and_publish_pir(client):
    try:
        motion = pir_sensor.value()
        payload = ujson.dumps({
            "motion": motion,
            "timestamp": time.time()
        })
        client.publish(PIR_TOPIC, payload)
        print(f"Published to {PIR_TOPIC}: {payload}")

    except Exception as e:
        print(f"PIR Read/Publish Error: {e}")

# Gas Sensor Reading
def read_and_publish_gas(client):
    try:
        gas_val = gas_sensor.read()
        payload = ujson.dumps({
            "gas": gas_val,
            "timestamp": time.time()
        })
        client.publish(GAS_TOPIC, payload)
        print(f"Published to {GAS_TOPIC}: {payload}")

    except Exception as e:
        print(f"Gas Sensor Read/Publish Error: {e}")

# LDR Reading
def read_and_publish_ldr(client):
    try:
        ldr_val = ldr_sensor.read()
        payload = ujson.dumps({
            "light": ldr_val,
            "timestamp": time.time()
        })
        client.publish(LDR_TOPIC, payload)
        print(f"Published to {LDR_TOPIC}: {payload}")

    except Exception as e:
        print(f"LDR Read/Publish Error: {e}")


def main():
    if not connect_wifi():
        print("Failed to connect to WiFi!")
        return
    
    try:
        client = connect_mqtt()
    except Exception as e:
        print(f"Failed to connect to MQTT: {e}")
        return

    while True:
        try:
            client.check_msg()  # Checking incoming LED control messages

            read_and_publish_dht(client)
            read_and_publish_pir(client)
            read_and_publish_gas(client)
            read_and_publish_ldr(client)

            time.sleep(5)

        except KeyboardInterrupt:
            print("\nShutting down.")
            break
        except Exception as e:
            print(f"Main loop error: {e}")
            time.sleep(2)


if __name__ == "__main__":
    main()
