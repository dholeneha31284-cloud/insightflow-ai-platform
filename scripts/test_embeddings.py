"""
Sprint 7
Embedding Test
"""

import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

response = client.models.embed_content(

    model="models/gemini-embedding-2",

    contents="Customer can request a refund within thirty days."

)

print("Embedding Generated Successfully")

print(len(response.embeddings[0].values))

print(response.embeddings[0].values[:10])