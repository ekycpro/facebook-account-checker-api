import os

import requests

api_key = os.environ["EKYCPRO_API_KEY"]
base_url = os.getenv("API_BASE_URL", "https://api.ekycpro.com")
payload = {
    "service_type": os.getenv("SERVICE_TYPE", "facebook"),
    "identifier": os.getenv("IDENTIFIER", "+14155550100"),
}

response = requests.post(
    f"{base_url}/v1/check",
    headers={"X-API-Key": api_key},
    json=payload,
    timeout=30,
)
response.raise_for_status()
print(response.json())
