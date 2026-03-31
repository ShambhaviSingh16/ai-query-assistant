"""
app.py
------
Flask web server — the backend of the application.

REST API:
  GET  /           → serves the chat UI
  POST /api/chat   → receives message, returns AI response as JSON
  POST /api/clear  → resets conversation memory
"""

from flask import Flask, request, jsonify, render_template
from chat_engine import create_chat_engine, get_response

app = Flask(__name__)

# Create one LLM + history pair when the app starts
llm, chat_history = create_chat_engine()


# ── Route 1: Serve the chat UI ────────────────────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html")


# ── Route 2: REST API — receive message, return AI response ──────────────────
@app.route("/api/chat", methods=["POST"])
def chat():
    """
    POST /api/chat
    Request:  { "message": "Hello!" }
    Response: { "response": "Hi there!..." }
    """
    data = request.get_json()

    if not data or "message" not in data:
        return jsonify({"error": "No message provided"}), 400

    user_message = data["message"].strip()

    if not user_message:
        return jsonify({"error": "Message cannot be empty"}), 400

    try:
        # Pass llm + chat_history + user message
        # chat_history is updated INSIDE get_response (memory is maintained)
        ai_response = get_response(llm, chat_history, user_message)
        return jsonify({"response": ai_response}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ── Route 3: Clear conversation history ──────────────────────────────────────
@app.route("/api/clear", methods=["POST"])
def clear_chat():
    """
    POST /api/clear
    Resets conversation memory by recreating the engine.
    """
    global llm, chat_history
    llm, chat_history = create_chat_engine()
    return jsonify({"message": "Conversation cleared successfully"}), 200


# ── Entry point ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True, port=5000)