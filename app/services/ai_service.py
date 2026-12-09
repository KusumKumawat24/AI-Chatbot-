
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=API_KEY)


def get_ai_response(question, history=None):
    try:
        prompt = f"""
You are a helpful AI assistant for Cloud Counselage.

Instructions:
1. Answer general questions using your knowledge.
2. Answer new and unseen questions too.
3. Understand the user's question and give relevant answers.
4. Use simple and polite language.
5. Do not invent official Cloud Counselage policies.
6. For company-specific information that you do not know,
   ask the user to contact the Cloud Counselage coordinator.
7. Keep answers clear and useful.

User question: {question}
"""

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        if response.text:
            return response.text

        return "Sorry, I could not generate an answer. Please try again."

    except Exception as e:
        print("Gemini API Error:", e)
        return "Sorry, I am unable to answer right now. Please try again."
