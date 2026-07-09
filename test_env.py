from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if api_key:
    print("✅ API Key Loaded Successfully")
    print(api_key[:10] + "...")
else:
    print("❌ GOOGLE_API_KEY not found")