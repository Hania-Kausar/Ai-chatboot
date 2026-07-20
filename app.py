from flask import Flask, render_template, request, jsonify
from chatbot import generate_response, clear_history

import os
import json
import threading
import webbrowser

from datetime import datetime

app = Flask(__name__)

# ==========================================
# Chat History Folder
# ==========================================

CHAT_FOLDER = "chat_history"

if not os.path.exists(CHAT_FOLDER):
    os.makedirs(CHAT_FOLDER)


# ==========================================
# Open Browser Automatically
# ==========================================

def open_browser():
    webbrowser.open("http://127.0.0.1:5000")


# ==========================================
# Home Page
# ==========================================

@app.route("/")
def home():
    return render_template("index.html")


# ==========================================
# Chat API
# ==========================================

@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    if not data:
        return jsonify({
            "reply": "No data received."
        })

    user_message = data.get("message", "").strip()

    if user_message == "":
        return jsonify({
            "reply": "Please type a message."
        })

    bot_reply = generate_response(user_message)

    # Save Chat
    chat = {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "user": user_message,
        "assistant": bot_reply
    }

    filename = datetime.now().strftime("%Y%m%d_%H%M%S") + ".json"

    with open(
        os.path.join(CHAT_FOLDER, filename),
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(chat, file, indent=4)

    return jsonify({
        "reply": bot_reply
    })


# ==========================================
# Clear Conversation
# ==========================================

@app.route("/clear", methods=["POST"])
def clear():

    clear_history()

    return jsonify({
        "status": "Conversation Cleared"
    })


# ==========================================
# Load Chat History
# ==========================================

@app.route("/history")
def history():

    history_data = []

    for file in sorted(os.listdir(CHAT_FOLDER)):

        if file.endswith(".json"):

            with open(
                os.path.join(CHAT_FOLDER, file),
                "r",
                encoding="utf-8"
            ) as f:

                history_data.append(json.load(f))

    return jsonify(history_data)


# ==========================================
# Run Application
# ==========================================

if __name__ == "__main__":

    # Automatically open browser
    threading.Timer(1.5, open_browser).start()

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )