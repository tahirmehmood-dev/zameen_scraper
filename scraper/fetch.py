import requests
import random
import time

HEADERS = {"User-Agent": "Mozilla/5.0"}

def fetch(url, timeout=10):
    res = requests.get(url, headers=HEADERS, timeout=timeout)
    res.raise_for_status()
    time.sleep(random.uniform(1.5, 3.0))
    return res.text
