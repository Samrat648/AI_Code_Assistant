import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:3b"

def generate_code(language, task, prompt):

    full_prompt = f"""
You are an AI Code Assistant.

Programming Language: {language}

Task: {task}

User Request:
{prompt}

Return only the code or explanation.
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": full_prompt,
            "stream": False
        }
    )

    if response.status_code == 200:
        return response.json()["response"]

    return "Unable to connect to Ollama."