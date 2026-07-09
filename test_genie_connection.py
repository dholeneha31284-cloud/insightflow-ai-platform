import os
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("DATABRICKS_TOKEN")

print(token[:10])