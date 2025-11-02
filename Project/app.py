import os
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import google.generativeai as genai


load_dotenv()

GEMINI_API_KEY = os.getenv("AIzaSyDMZOjBzcDFNGHTn6H3IdrTyFMFLC4F0v4")
if not GEMINI_API_KEY==GEMINI_API_KEY:
    raise RuntimeError("Put your real Gemini API key in GEMINI_API_KEY.")

genai.configure(api_key=GEMINI_API_KEY)

# Model (fast & affordable)
model= genai.GenerativeModel("gemini-2.5-flash-lite")




app = Flask(__name__, static_folder="static", template_folder="templates")
CORS(app)


# ------------------------------
# Routes
# ------------------------------

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/explain", methods=["POST"])
def explain_code():
    code = request.form.get("code", "")
    level = request.form.get("level", "beginner")
    language = request.form.get("language", "Python")

    if not code.strip():
        return jsonify({"error": "No code provided"}), 400

    prompt = f"""
You are an expert software engineer and educator.
Explain the following {language} code for a {level} developer.

Please describe:
- The purpose of the code
- How each function or class works
- Key logic and syntax of {language}
- Any best practices or potential improvements

Code ({language}):
{code}
"""

    try:
        response = model.generate_content(prompt)
        explanation = response.text
    except Exception as e:
        explanation = f"⚠️ Error using Gemini API: {e}"

    return render_template("index.html",
                           code=code,
                           explanation=explanation,
                           level=level,
                           language=language)


if __name__ == "__main__":
    app.run(debug=True,port=5000)

