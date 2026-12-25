import random
import time
import requests

URL = "http://127.0.0.1:5000/api/telemetry"
faults = ["", "", "", "", "E01_SENSOR_JAM", "E02_OVERLOAD"]

while True:
    fault = random.choice(faults)
    payload = {
        "line_id": "LINE-1",
        "item_count": 0 if fault else random.randint(1, 5),
        "status": "FAULT" if fault else "RUNNING",
        "fault_code": fault,
    }
    try:
        requests.post(URL, json=payload, timeout=2)
    except Exception as e:
        print("Waiting for server:", e)
    time.sleep(2)