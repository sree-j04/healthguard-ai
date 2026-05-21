"""
HealthGuard AI - Clinical Decision Support Chatbot
A Deloitte-ready healthcare AI assistant for hospital staff triage,
drug interaction checks, and lab result interpretation.
"""

from flask import Flask, render_template, request, jsonify, session
from dotenv import load_dotenv
from src.chatbot import HealthcareBot
import os
import uuid

load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "healthguard-dev-secret-2025")

bot = HealthcareBot()


@app.route("/")
def index():
    if "session_id" not in session:
        session["session_id"] = str(uuid.uuid4())
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "").strip()
    session_id = session.get("session_id", str(uuid.uuid4()))

    if not user_message:
        return jsonify({"error": "Empty message"}), 400

    response = bot.respond(user_message, session_id)
    return jsonify(response)


@app.route("/api/reset", methods=["POST"])
def reset():
    session_id = session.get("session_id")
    if session_id:
        bot.reset_session(session_id)
    return jsonify({"status": "ok"})


@app.route("/api/health")
def health():
    return jsonify({"status": "healthy", "model": "HealthGuard AI v1.0"})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)