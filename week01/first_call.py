import os, time, requests
from dotenv import load_dotenv

load_dotenv()
MODEL = "gemini-3.5-flash-lite"
url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
headers = {"x-goog-api-key": os.environ["GEMINI_API_KEY"]}

body = {
    "contents": [{"parts": [{"text": "Explain RAG in 2 sentences."}]}],
    "generationConfig": {"temperature": 1.0, "seed": 42},
}

for i in range(1):
    start = time.perf_counter()
    try:
        resp = requests.post(url, headers=headers, json=body, timeout=30)
        resp.raise_for_status()
    except requests.exceptions.Timeout:
        print(f"--- Run {i + 1} | Timed out. Safe to retry.")
        continue          # skip to the next run instead of crashing
    except requests.exceptions.ConnectionError:
        print(f"--- Run {i + 1} | No connection. Check your internet.")
        continue
    except requests.exceptions.HTTPError as e:
        code = e.response.status_code
        if code in (401, 403):
            print("Bad or missing API key. Check .env.")
            break         # every run will fail the same way, so stop
        elif code == 429:
            print(f"--- Run {i + 1} | Rate limited. Wait and retry.")
            continue
        else:
            print(f"--- Run {i + 1} | HTTP {code}: {e.response.text[:200]}")
            continue
    else:
        # only runs when the request succeeded
        elapsed = time.perf_counter() - start
        data = resp.json()
        print(f"--- Run {i + 1} | Latency: {elapsed:.2f}s | "
              f"Output tokens: {data['usageMetadata']['candidatesTokenCount']}")
        print(data["candidates"][0]["content"]["parts"][0]["text"])