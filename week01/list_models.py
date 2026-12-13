import os, requests
from dotenv import load_dotenv

load_dotenv()
resp = requests.get(
    "https://generativelanguage.googleapis.com/v1beta/models",
    headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"]},
    timeout=30,
)
resp.raise_for_status()

for m in resp.json()["models"]:
    if "generateContent" in m.get("supportedGenerationMethods", []):
        print(m["name"])