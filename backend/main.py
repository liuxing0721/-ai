from flask import Flask, request, jsonify
from agent import run_task
import os, logging
from dotenv import load_dotenv

load_dotenv()
import openai
openai.api_key = os.getenv("OPENAI_API_KEY")

logging.basicConfig(filename="logs/tasks.log", level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")

app = Flask(__name__)

@app.route("/api/task", methods=["POST"])
def handle_task():
    data = request.json
    prompt = data.get("prompt", "")
    if not prompt:
        return jsonify({"error": "prompt 不能为空"}), 400
    result = run_task(prompt)
    logging.info(f"Prompt: {prompt[:50]}..., Model: {result['model']}, Tokens: {result['tokens_used']}")
    return jsonify(result)

if __name__=="__main__":
    os.makedirs("logs", exist_ok=True)
    app.run(host="0.0.0.0", port=8000, debug=True)
