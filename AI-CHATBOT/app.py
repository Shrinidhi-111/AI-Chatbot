from flask import Flask, render_template, request, jsonify, session
import google.generativeai as genai
from datetime import datetime
import os
app = Flask(__name__)
app.secret_key = "change-this-to-any-random-secret-string"

genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

SYSTEM_PROMPT = "You are a friendly and helpful assistant. Keep answers clear and concise. If you are not certain about a fact, say so honestly instead of guessing."

@app.route("/")
def home():
    session["history"] = []
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "").strip()
    if not user_message:
        return jsonify({"reply": "Please type something first!"})

    history = session.get("history", [])

    try:
        gemini_history = []
        for msg in history:
            role = "user" if msg["role"] == "user" else "model"
            gemini_history.append({"role": role, "parts": [msg["content"]]})

        chat_session = model.start_chat(history=gemini_history)
        today = datetime.now().strftime("%B %d, %Y")
        full_prompt = SYSTEM_PROMPT + f"\n\nToday's date is {today}." + "\n\n" + user_message
        response = chat_session.send_message(full_prompt)
        bot_reply = response.text
    except Exception as e:
        bot_reply = f"Sorry, something went wrong: {str(e)}"

    history.append({"role": "user", "content": user_message})
    history.append({"role": "assistant", "content": bot_reply})
    session["history"] = history[-10:]

    return jsonify({"reply": bot_reply})

@app.route("/clear", methods=["POST"])
def clear():
    session["history"] = []
    return jsonify({"status": "cleared"})

if __name__ == "__main__":
    app.run(debug=True)