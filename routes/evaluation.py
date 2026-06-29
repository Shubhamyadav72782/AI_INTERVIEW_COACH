from flask import Blueprint, request, render_template, session, redirect, url_for

from services.evaluation_service import evaluate_answer

evaluation = Blueprint("evaluation", __name__)


@evaluation.route("/evaluate_answer", methods=["POST"])
def evaluate():

    if "user" not in session:
        return redirect(url_for("auth.login"))

    question = request.form["question"]
    answer = request.form["answer"]

    result = evaluate_answer(question, answer)

    # Save current result
    session["last_result"] = result

    # Count score
    if "score" not in session:
        session["score"] = 0

    if "8/10" in result:
        session["score"] += 8
    elif "9/10" in result:
        session["score"] += 9
    elif "10/10" in result:
        session["score"] += 10
    elif "7/10" in result:
        session["score"] += 7
    elif "6/10" in result:
        session["score"] += 6
    elif "5/10" in result:
        session["score"] += 5

    return render_template(
        "evaluation_result.html",
        result=result
    )


@evaluation.route("/next_question")
def next_question():

    if "user" not in session:
        return redirect(url_for("auth.login"))

    session["current_question"] += 1

    if session["current_question"] >= len(session["questions"]):
        return redirect(url_for("interview.report"))

    return redirect(url_for("interview.start"))