# optimizer/core.py
import os
from openai import OpenAI
from dotenv import load_dotenv
from .prompts import OPTIMIZE_PROMPT

# -----------------------------------------------------------
# 1️⃣ Load environment variables (.env file with API key)
# -----------------------------------------------------------
load_dotenv()  
# Now Python knows your OPENAI_API_KEY

# -----------------------------------------------------------
# 2️⃣ Initialize OpenAI client
# -----------------------------------------------------------
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
# We read the key from the environment and use it here

# -----------------------------------------------------------
# 3️⃣ Function to optimize user code
# -----------------------------------------------------------
def optimize_code(user_code: str) -> str:
    """
    Takes a Python code snippet and returns optimized code + explanation.
    """
    # Combine system instruction and user input into one prompt
    prompt = f"{OPTIMIZE_PROMPT}\n\nCode:\n```python\n{user_code}\n```"

    # -----------------------------------------------------------
    # 4️⃣ Send request to OpenAI model
    # -----------------------------------------------------------
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",  # lightweight GPT-4 model
            messages=[
                {"role": "system", "content": "You are a professional Python code optimizer."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.4,  # less randomness = more consistent results
        )

        # -----------------------------------------------------------
        # 5️⃣ Extract and return AI's reply
        # -----------------------------------------------------------
        return response.choices[0].message.content.strip()

    except Exception as e:
        # Handles network or auth errors gracefully
        return f"⚠️ Error: {str(e)}"
