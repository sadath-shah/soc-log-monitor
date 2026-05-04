import requests
import random
import time
from datetime import datetime

URL = "http://127.0.0.1:5000/log"

events = ["failed_login", "failed_login", "failed_login", "login_success"]

def generate_log():
    return {
        "timestamp": str(datetime.now()),
        "ip": f"192.168.1.{random.randint(1,255)}",
        "event": random.choice(events),
        "username": random.choice(["admin", "user1", "test"])
    }

while True:
    log = generate_log()
    try:
        requests.post(URL, json=log)
        print("Sent:", log)
    except:
        print("Server not running")
    time.sleep(2)