# ESP32 IoT Multi-Sensor System using MQTT and Wokwi
---

## Overview
This project demonstrates how an **ESP32** microcontroller can collect data from multiple sensors — DHT22, PIR, Gas (MQ-2), and LDR — and publish it to an **MQTT broker** for remote monitoring.  
It also controls **LEDs** based on sensor values or MQTT commands, simulating an intelligent IoT system entirely within the **Wokwi simulator**.

---

## Features
- 🌡️ **DHT22 Sensor** – Measures temperature and humidity  
- 🕵️‍♂️ **PIR Sensor** – Detects motion  
- 💨 **Gas Sensor (MQ-2)** – Detects gas levels  
- 💡 **LDR Sensor** – Measures light intensity  
- 🔴🟢 **LED Indicators** – Represent system alerts or control feedback  
- 📡 **MQTT Connectivity** – Publishes live data and receives LED control commands  
- 🧩 **Wokwi Simulation** – Runs fully online, no hardware needed  

---

## Hardware Components
| Component | Description | ESP32 Pin |
|------------|--------------|-----------|
| DHT22 | Temperature & Humidity Sensor | GPIO 33 |
| PIR Sensor | Motion Detector | GPIO 32 |
| MQ-2 Gas Sensor | Gas Detection (Analog Output) | GPIO 34 |
| LDR + 10kΩ Resistor | Light Detection | GPIO 35 |
| LED1 (Red) | Status Indicator | GPIO 23 |
| LED2 (Green) | Status Indicator | GPIO 22 |

---

## Software Used
- **Platform:** [Wokwi IoT Simulator](https://wokwi.com)
- **Language:** MicroPython  
- **MQTT Broker:** HiveMQ Cloud / Public Mosquitto Broker  
- **Libraries:**  
  - `umqtt.simple`  
  - `machine`  
  - `time`  
  - `dht`

---

## commands

---

## 1. Subscribe Commands

### All topics
```bash
mosquitto_sub -h test.mosquitto.org -t "mqtt-demo/#"

## 2. Publish Commands

### Turn LED1 (RED LED) ON
```bash
mosquitto_pub -h test.mosquitto.org -t "mqtt-demo/led1" -m "on"

### Turn LED1 (RED LED) OFF
```bash
mosquitto_pub -h test.mosquitto.org -t "mqtt-demo/led1" -m "off"

### Turn LED2 (GREEN LED) ON
```bash
mosquitto_pub -h test.mosquitto.org -t "mqtt-demo/led2" -m "on"

### Turn LED2 (GREEN LED) OFF
```bash
mosquitto_pub -h test.mosquitto.org -t "mqtt-demo/led2" -m "off"

---