import google.generativeai as genai
from config import Config
import re

genai.configure(api_key=Config.GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


def generate_questions(job_role, resume_text):

    prompt = f"""
You are a Senior Technical Interviewer.

Generate EXACTLY 10 interview questions.

Job Role:
{job_role}

Candidate Resume:
{resume_text}

Rules:
- Ask only technical interview questions.
- Mix Easy, Medium and Hard questions.
- Return only the questions.
- One question per line.
- Do not add headings.
- Do not add explanations.
- Do not number the questions.
"""

    try:

        response = model.generate_content(prompt)

        lines = response.text.split("\n")

        questions = []

        for line in lines:

            line = line.strip()

            if not line:
                continue

            # Remove numbering like:
            # 1.
            # 1)
            # Question 1:
            line = re.sub(
                r'^(Question\s*)?\d+[\.\):\-]*\s*',
                '',
                line,
                flags=re.IGNORECASE
            )

            if len(line) > 10:
                questions.append(line)

        return questions

    except Exception:

        return [
            "Unable to generate interview questions."
        ]