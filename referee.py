import os
import json
from google import genai
from dotenv import load_dotenv
load_dotenv()


# Create client
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def compare_tools(user_need: str):
    prompt = f"""
You are a neutral technical referee.

Your job is to compare multiple options and explain trade-offs.
Do NOT give a single biased answer.

Options:
1. Gemini API
2. OpenAI API

User needs:
"{user_need}"

Return STRICT JSON ONLY.
No markdown. No explanation outside JSON.

JSON schema:
{{
  "comparison": {{
    "Gemini API": {{
      "pros": [],
      "cons": [],
      "best_for": "",
      "risks": ""
    }},
    "OpenAI API": {{
      "pros": [],
      "cons": [],
      "best_for": "",
      "risks": ""
    }}
  }},
  "trade_offs": [],
  "recommendation": "",
  "reasoning": ""
}}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    text = response.text.strip()

    # Safe JSON extraction
    start = text.find("{")
    end = text.rfind("}") + 1

    return json.loads(text[start:end])
