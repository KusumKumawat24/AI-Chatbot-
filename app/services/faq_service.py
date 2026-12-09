
import json
import os
from difflib import get_close_matches

FAQ_FILE = os.path.join(
    os.path.dirname(__file__),
    "..",
    "knowledge_base",
    "faqs.json"
)

def get_faq_answer(question):
    try:
        with open(FAQ_FILE, "r", encoding="utf-8") as file:
            faqs = json.load(file)

        question = question.lower().strip()

        # Exact match
        if question in faqs:
            return faqs[question]

        # Similar question matching
        matches = get_close_matches(
            question,
            faqs.keys(),
            n=1,
            cutoff=0.6
        )

        if matches:
            return faqs[matches[0]]

        return None

    except Exception as e:
        print("FAQ Error:", e)
        return None
