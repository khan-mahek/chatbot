import os
import json
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

app = Flask(__name__)

# IMPORTANT: yahan api_key mat likho
client = OpenAI()

BRAIN_FILE = "brain.json"

def load_brain():
    try:
        with open(BRAIN_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {"english": {}, "urdu": {}}

brain = load_brain()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_msg = request.json.get("message", "").lower()

    if user_msg in brain.get("english", {}):
        return jsonify({"reply": brain["english"][user_msg]})

    if user_msg in brain.get("urdu", {}):
        return jsonify({"reply": brain["urdu"][user_msg]})

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Reply in the same language as the user (English or Roman Urdu)."},
                {"role": "user", "content": user_msg}
            ]
        )
        return jsonify({"reply": response.choices[0].message.content})

    except Exception as e:
        print("ERROR:", e)
        return jsonify({"reply": "AI service not available 😔"})

if __name__ == "__main__":
    app.run(debug=True)
