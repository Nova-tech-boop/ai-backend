from flask import Flask, request, jsonify
import google.generativeai as genai
import os

app = Flask(__name__)

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash")

@app.route("/")
def home():
    return "AI backend is running"

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data.get("question")

    response = model.generate_content(question)

    return jsonify({
        "answer": response.text
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)