import requests
import os

def ask_llm(context, message):

    res = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {os.getenv('OPENROUTER_API_KEY')}"
        },
        json={
            "model": "deepseek/deepseek-chat",
            "messages": [
                {"role": "system", "content": "Use ONLY context."},
                {"role": "user", "content": f"{context}\n\nQ:{message}"}
            ],
            "temperature": 0.3,
            "max_tokens": 500
        }
    )

    return res.json()["choices"][0]["message"]["content"]
