import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import sys

sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))
from providers import deepseek_provider

load_dotenv()
app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/generate-story", methods=["POST"])
def generate_story():
    try:
        data = request.get_json()
        situation = data.get("situation")
        thought = data.get("thought")
        emotion = data.get("emotion")
        inspiration = data.get("inspiration")
        length = data.get("length", "long")

        if not all([situation, thought, emotion, inspiration]):
            return jsonify({"error": "所有输入项均不能为空！"}), 400

        story = deepseek_provider.get_story(situation, thought, emotion, inspiration, length)

        if story:
            return jsonify({"story": story})
        else:
            return jsonify({"error": "AI引擎在创作时遇到了问题。"}), 500

    except Exception as e:
        print(f"An error occurred in app.py: {e}")
        return jsonify({"error": "服务器内部错误。"}), 500