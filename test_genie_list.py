import os
import requests
from dotenv import load_dotenv

load_dotenv()

HOST = os.getenv("DATABRICKS_HOST")
TOKEN = os.getenv("DATABRICKS_TOKEN")

headers = {
    "Authorization": f"Bearer {TOKEN}"
}

response = requests.get(
    f"{HOST}/api/2.0/genie/spaces",
    headers=headers
)

print(response.status_code)
print(response.text)