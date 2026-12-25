import os
from dotenv import load_dotenv
from google import genai
from openai import OpenAI

load_dotenv()

# Gemini configuration
api_key = os.getenv("GEMINI_API_KEY")

gemini_client = genai.Client(api_key=api_key) if api_key else None

# Local Qwen
local_client = OpenAI(
    base_url="http://127.0.0.1:1234/v1",
    api_key="lm-studio",
    timeout=60.0
)


def generate_answer(prompt):

    gemini_error = None

    # Try Gemini first
    if gemini_client:

        try:
            response = gemini_client.models.generate_content(
                model="gemini-3.8-flash",
                contents=prompt
            )

            if response.text and response.text.strip():
                return response.text

            gemini_error = "Gemini returned an empty response."

        except Exception as e:
            gemini_error = str(e)
            print(f"Gemini unavailable: {e}")
            print("Switching to local Qwen...")

    else:
        gemini_error = "Gemini API key not configured."

    # Try local Qwen
    try:
        response = local_client.chat.completions.create(
            model="qwen3-4b-instruct-2507",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.7
        )

        answer = response.choices[0].message.content

        if answer and answer.strip():
            return answer

        raise ValueError("Qwen returned an empty response.")

    except Exception as e:
        raise RuntimeError(
            "Both AI models failed.\n"
            f"Gemini error: {gemini_error}\n"
            f"Qwen error: {e}"
        )