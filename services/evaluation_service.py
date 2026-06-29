import google.generativeai as genai
from config import Config

# Configure Gemini
genai.configure(api_key=Config.GEMINI_API_KEY)

# Load Gemini Model
model = genai.GenerativeModel("gemini-2.5-flash")


def evaluate_answer(question, answer):

    if not answer.strip():
        return "<h2>Please enter your answer.</h2>"

    prompt = f"""
You are a Senior Technical Interviewer.

Evaluate the candidate's answer professionally.

Question:
{question}

Candidate Answer:
{answer}

Return ONLY clean HTML.

Do NOT use markdown.

Use this structure:

<h2>⭐ Score</h2>

Give score out of 10.

<h2>✅ Correct Answer</h2>

Explain the ideal answer.

<h2>💡 Feedback</h2>

Explain what is good and what is missing.

<h2>📚 Improvement Tips</h2>

Give practical suggestions.
"""

    try:
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"<h2>Error</h2><p>{str(e)}</p>"