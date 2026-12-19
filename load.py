import os, requests
from dotenv import load_dotenv

load_dotenv()
key = os.environ["CTA_BUS_KEY"]

r = requests.get(
    "https://www.ctabustracker.com/bustime/api/v3/getvehicles",
    params={"key": key, "rt": "22", "format": "json"},
    timeout=10,
)
print(r.status_code)