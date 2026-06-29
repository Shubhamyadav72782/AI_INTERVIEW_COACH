# 🤖 AI Interview Coach

An AI-powered Interview Preparation Platform built with Flask and Gemini AI.

The application helps users upload their resume, receive AI-powered resume analysis, generate interview questions based on their resume, evaluate answers, and download a professional interview report.

---

# 🚀 Features

## 🔐 Authentication

- User Signup
- User Login
- Secure Password Encryption
- Logout

---

## 📄 Resume Analysis

- Upload Resume (PDF)
- Extract Resume Text
- AI Resume Analysis using Gemini
- Technical Skills Detection
- Project Analysis
- Strengths & Weaknesses
- Career Suggestions

---

## 🎤 AI Mock Interview

- Select Job Role
- AI Generates Technical Questions
- One Question at a Time
- Answer Submission
- AI Evaluation
- Score Generation
- Correct Answer
- Feedback
- Improvement Tips

---

## 📊 Interview Report

- Overall Score
- Percentage
- Performance Rating
- Download PDF Report

---

# 🛠 Tech Stack

### Backend

- Python
- Flask
- SQLAlchemy

### Database

- SQLite

### AI

- Google Gemini API

### Frontend

- HTML
- CSS
- Jinja2

### Libraries

- PyPDF
- ReportLab
- bcrypt
- python-dotenv

---

# 📂 Project Structure

```
AI_INTERVIEW_COACH/

│

├── app.py

├── config.py

├── db.py

├── models.py

│

├── routes/

│ ├── auth.py

│ ├── resume.py

│ ├── interview.py

│ └── evaluation.py

│

├── services/

│ ├── ai_service.py

│ ├── pdf_service.py

│ ├── interview_service.py

│ ├── evaluation_service.py

│ └── report_service.py

│

├── templates/

├── static/

├── uploads/

└── requirements.txt
```

---

# ⚙ Installation

Clone Repository

```bash
git clone <repository-url>
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Install Packages

```bash
pip install -r requirements.txt
```

Run

```bash
python app.py
```

---

# 🔑 Environment Variables

Create a `.env` file

```
SECRET_KEY=your_secret_key

GEMINI_API_KEY=your_gemini_api_key
```

---

# 📸 Screenshots

- Login Page
- Dashboard
- Resume Analysis
- Interview Questions
- AI Evaluation
- Interview Report

(Add screenshots after deployment.)

---

# 👨‍💻 Developer

**Shubham Yadav**

B.Tech Computer Science Engineering

IMS Engineering College

---

# ⭐ Future Improvements

- Voice Interview
- AI Chat Interviewer
- Performance Dashboard
- Analytics
- Leaderboard
- Cloud Deployment
- Email Report

---

## ⭐ If you like this project, give it a Star.