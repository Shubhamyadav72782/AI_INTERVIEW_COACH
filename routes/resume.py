from flask import Blueprint, render_template, request, redirect, url_for, session
from services.pdf_service import extract_resume_text
from services.ai_service import analyze_resume
import os

resume = Blueprint("resume", __name__)


@resume.route("/resume")
def resume_page():

    if "user" not in session:
        return redirect(url_for("auth.login"))

    return render_template("upload_resume.html")


@resume.route("/upload_resume", methods=["POST"])
def upload_resume():

    if "user" not in session:
        return redirect(url_for("auth.login"))

    # Check if file is selected
    if "resume" not in request.files:
        return "No file uploaded."

    file = request.files["resume"]

    if file.filename == "":
        return "Please select a PDF."

    # Allow only PDF files
    if not file.filename.lower().endswith(".pdf"):
        return "Only PDF files are allowed."

    # Create uploads folder if it doesn't exist
    os.makedirs("uploads", exist_ok=True)

    # Save file
    file_path = os.path.join("uploads", file.filename)
    file.save(file_path)

    # Extract resume text
    resume_text = extract_resume_text(file_path)

    # Analyze resume using Gemini AI
    analysis = analyze_resume(resume_text)

    # Show analysis page
    return render_template(
        "resume_analysis.html",
        analysis=analysis
    )