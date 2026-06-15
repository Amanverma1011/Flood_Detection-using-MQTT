import sqlite3
import json
import paho.mqtt.client as mqtt
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "data", "flood.db")

print("Using Database:", DB_PATH)

def save_to_db(data):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO sensor_data
    (timestamp, water_level, rainfall, status)
    VALUES (?, ?, ?, ?)
    """,
    (
        data["timestamp"],
        data["water_level"],
        data["rainfall"],
        data["status"]
    ))

    conn.commit()
    conn.close()

def on_message(client, userdata, msg):

    payload = json.loads(msg.payload.decode())

    print("Received:", payload)

    save_to_db(payload)

client = mqtt.Client()

client.on_message = on_message

client.connect("localhost",1883)

client.subscribe("flood/data")

print("Listening for flood data...")

client.loop_forever()