
import os
from dotenv import load_dotenv
from google import genai
from openai import OpenAI

load_dotenv()

# Gemini configuration
api_key = os.getenv("GEMINI_API_KEY")

gemini_client = genai.Client(api_key=api_key) if api_key else None

# Local Qwen configuration through LM Studio
local_client = OpenAI(
    base_url="http://127.0.0.1:1234/v1",
    api_key="lm-studio"
)


def generate_answer(prompt):

    # Try Gemini first
    if gemini_client:
        try:
            response = gemini_client.models.generate_content(
                model="gemini-3.8-flash",
                contents=prompt
            )

            if response.text:
                return response.text

        except Exception as e:
            print(f"Gemini unavailable: {e}")
            print("Switching to local Qwen...")

    # Use Qwen as fallback
    try:
        response = local_client.chat.completions.create(
            model="qwen3-4b-instruct-2507",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.7
        )

        return response.choices[0].message.content

    except Exception as e:
        raise RuntimeError(
            f"Both Gemini and local Qwen failed. Error: {e}"
        )