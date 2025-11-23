# optimizer/client.py
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama3-8b-8192")

if not GROQ_API_KEY:
    raise RuntimeError("Set GROQ_API_KEY in your .env file")

client = Groq(api_key=GROQ_API_KEY)

def optimize_code(prompt_messages, model=GROQ_MODEL, max_tokens=800, temperature=0.0):
    """
    prompt_messages = list like [{'role': 'user', 'content': '...'}]
    Returns Groq response similar to OpenAI format.
    """

    try:
        response = client.chat.completions.create(
            model=model,
            messages=prompt_messages,
            max_tokens=max_tokens,
            temperature=temperature,
        )
        return response
    
    except Exception as e:
        return {
            "choices": [{
                "message": {
                    "content": f"⚠️ Groq Error: {str(e)}"
                }
            }],
            "model": model,
            "usage": {"completion_tokens": 0, "total_tokens": 0}
        }
