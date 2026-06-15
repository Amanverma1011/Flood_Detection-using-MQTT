import paho.mqtt.client as mqtt
import random
import json
import time
from datetime import datetime

client = mqtt.Client()

client.connect("localhost",1883)

while True:

    water_level = random.randint(20,100)
    rainfall = random.randint(0,50)

    if water_level > 80:
        status = "Danger"
    elif water_level > 60:
        status = "Warning"
    else:
        status = "Safe"

    payload = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "water_level": water_level,
        "rainfall": rainfall,
        "status": status
    }

    client.publish(
        "flood/data",
        json.dumps(payload)
    )

    print(payload)

    time.sleep(5)