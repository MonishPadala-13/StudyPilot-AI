import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("models/gemini-2.5-flash")


def ask_ai(question, context):

    prompt = f"""
You are StudyPilot AI.

You are an expert study mentor.

Student Information:

{context}

Student Question:

{question}

Give practical, personalized advice.

Be encouraging.

Keep the answer under 200 words.
"""

    response = model.generate_content(prompt)

    return response.text