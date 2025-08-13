import requests
from config import ENDPOINT, MODEL

def call_ollama(system_prompt, user_prompt):
    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        "stream": False
    }
    response = requests.post(ENDPOINT, json=payload)
    response.raise_for_status()
    return response.json()["message"]["content"].strip()
