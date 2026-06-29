from flask import Flask, render_template, session, redirect, url_for
from config import Config
from db import db
from models import User

from routes.auth import auth
from routes.resume import resume
from routes.interview import interview
from routes.evaluation import evaluation

app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)

app.secret_key = app.config["SECRET_KEY"]

app.register_blueprint(auth)
app.register_blueprint(resume)
app.register_blueprint(interview)
app.register_blueprint(evaluation)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect(url_for("auth.login"))

    return render_template("dashboard.html")


if __name__ == "__main__":

    with app.app_context():
        db.create_all()

    app.run(debug=True)