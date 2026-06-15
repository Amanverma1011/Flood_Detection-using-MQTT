import os

folders = [
    "FloodDetection/publisher",
    "FloodDetection/subscriber",
    "FloodDetection/dashboard"
]

files = [
    "FloodDetection/publisher/mock_sensor.py",

    "FloodDetection/subscriber/mqtt_subscriber.py",
    "FloodDetection/subscriber/google_sheet.py",

    "FloodDetection/dashboard/app.py",

    "FloodDetection/credentials.json",
    "FloodDetection/requirements.txt",
    "FloodDetection/data.json"
]

# Create folders
for folder in folders:
    os.makedirs(folder, exist_ok=True)

# Create files
for file in files:
    with open(file, "w", encoding="utf-8") as f:
        pass

print("✅ FloodDetection project structure created successfully!")