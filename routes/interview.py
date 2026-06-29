from flask import Blueprint, render_template, request, session, redirect, url_for, send_file
import os

from services.pdf_service import extract_resume_text
from services.interview_service import generate_questions
from services.report_service import generate_pdf

interview = Blueprint("interview", __name__)


@interview.route("/generate_questions", methods=["POST"])
def generate():

    if "user" not in session:
        return redirect(url_for("auth.login"))

    job_role = request.form["job_role"]

    upload_folder = "uploads"

    if not os.path.exists(upload_folder):
        return "Please upload your resume first."

    files = os.listdir(upload_folder)

    if not files:
        return "Please upload your resume first."

    resume_path = os.path.join(upload_folder, files[-1])

    resume_text = extract_resume_text(resume_path)

    questions = generate_questions(job_role, resume_text)

    # Interview Session
    session["questions"] = questions
    session["current_question"] = 0
    session["score"] = 0
    session["answers"] = []
    session["job_role"] = job_role

    return redirect(url_for("interview.start"))


@interview.route("/interview")
def start():

    if "user" not in session:
        return redirect(url_for("auth.login"))

    if "questions" not in session:
        return redirect(url_for("dashboard"))

    index = session["current_question"]
    questions = session["questions"]

    if index >= len(questions):
        return redirect(url_for("interview.report"))

    return render_template(
        "interview.html",
        question=questions[index],
        number=index + 1,
        total=len(questions),
        role=session["job_role"]
    )


@interview.route("/report")
def report():

    if "user" not in session:
        return redirect(url_for("auth.login"))

    total_questions = len(session.get("questions", []))
    total_marks = total_questions * 10

    score = session.get("score", 0)

    percentage = 0

    if total_marks > 0:
        percentage = round((score / total_marks) * 100)

    if percentage >= 80:
        performance = "Excellent ⭐⭐⭐⭐⭐"
    elif percentage >= 60:
        performance = "Good ⭐⭐⭐⭐"
    elif percentage >= 40:
        performance = "Average ⭐⭐⭐"
    else:
        performance = "Needs Improvement ⭐⭐"

    # Save for PDF
    session["percentage"] = percentage
    session["performance"] = performance
    session["total_marks"] = total_marks

    return render_template(
        "report.html",
        score=score,
        total=total_marks,
        percentage=percentage,
        performance=performance
    )


@interview.route("/generate_pdf")
def generate_pdf_report():

    if "user" not in session:
        return redirect(url_for("auth.login"))

    file_path = generate_pdf(
        username=session["user"],
        score=session.get("score", 0),
        total=session.get("total_marks", 0),
        percentage=session.get("percentage", 0),
        performance=session.get("performance", "")
    )

    return send_file(
        file_path,
        as_attachment=True
    )


@interview.route("/finish")
def finish():

    session.pop("questions", None)
    session.pop("current_question", None)
    session.pop("answers", None)
    session.pop("job_role", None)
    session.pop("score", None)
    session.pop("percentage", None)
    session.pop("performance", None)
    session.pop("total_marks", None)

    return redirect(url_for("dashboard"))