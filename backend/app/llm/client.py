import requests

LM_STUDIO_URL = "http://127.0.0.1:1234/v1/chat/completions"
MODEL = "mistralai/mistral-7b-instruct-v0.3"

def call_llm(prompt: str) -> str:
    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": prompt
                    }
                ]
            }
        ],
        "temperature": 0.7
    }

    print("[LM] Sending request to LM Studio")

    response = requests.post(
        LM_STUDIO_URL,
        json=payload,
        timeout=180
    )

    if not response.ok:
        print("[LM ERROR]", response.status_code)
        print(response.text)
        response.raise_for_status()

    data = response.json()

    return data["choices"][0]["message"]["content"][0]["text"]
import requests

LM_STUDIO_URL = "http://127.0.0.1:1234/v1/chat/completions"
MODEL_NAME = "mistralai/mistral-7b-instruct-v0.3"


def call_llm(prompt: str) -> str:
    """
    Sends a SINGLE STRING prompt to LM Studio
    and ALWAYS returns a STRING response.
    """

    print("[LM] Sending request to LM Studio")

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.7,
        "max_tokens": 1024
    }

    response = requests.post(
        LM_STUDIO_URL,
        json=payload,
        timeout=120
    )

    if response.status_code != 200:
        print("[LM ERROR]", response.status_code)
        print(response.text)
        raise RuntimeError(response.text)

    data = response.json()

    # 🔥 THIS IS THE IMPORTANT LINE 🔥
    content = data["choices"][0]["message"]["content"]

    if not isinstance(content, str):
        raise TypeError("LM response content is not a string")

    return content.strip()
