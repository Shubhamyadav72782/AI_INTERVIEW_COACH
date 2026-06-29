import google.generativeai as genai
from config import Config

# Configure Gemini
genai.configure(api_key=Config.GEMINI_API_KEY)

# Load Model
model = genai.GenerativeModel("gemini-2.5-flash")


def analyze_resume(resume_text):

    if not resume_text.strip():
        return "<h2>No resume text found.</h2>"

    prompt = f"""
You are an expert Technical Recruiter.

Analyze the candidate's resume.

Return the response ONLY in clean HTML.

Rules:
- Do NOT return Markdown.
- Do NOT use ```html.
- Use only HTML tags.
- Use <h2> for headings.
- Use <ul> and <li> for bullet points.
- Make the response professional.

Create these sections:

<h2>💻 Technical Skills</h2>

<h2>📂 Projects</h2>

<h2>💪 Strengths</h2>

<h2>⚠ Weaknesses</h2>

<h2>🎯 Suitable Job Roles</h2>

<h2>🚀 Career Suggestions</h2>

Resume:

{resume_text}
"""

    try:

        response = model.generate_content(prompt)

        return response.text

    except Exception as e:

        return f"<h2>Error</h2><p>{str(e)}</p>"