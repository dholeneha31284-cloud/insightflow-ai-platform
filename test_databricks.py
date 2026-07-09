import os
import requests
from dotenv import load_dotenv

load_dotenv()

host = os.getenv("DATABRICKS_HOST")
token = os.getenv("DATABRICKS_TOKEN")

headers = {
    "Authorization": f"Bearer {token}"
}

response = requests.get(
    f"{host}/api/2.0/workspace/get-status",
    headers=headers,
    params={"path": "/"}
)

print(response.status_code)
print(response.text)