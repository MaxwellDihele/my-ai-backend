from flask import Blueprint, request, jsonify

from core.auth import authenticate
from core.router import detect_intent
from core.limiter import rate_limit

from services.rag import search
from services.context import build_context
from services.llm import ask_llm

chat_bp = Blueprint("chat", __name__)

@chat_bp.route("/", methods=["POST"])
def chat():

    data = request.json
    api_key = data["api_key"]
    message = data["message"]

    client = authenticate(api_key)
    if not client:
        return {"error": "unauthorized"}, 401

    if not rate_limit(client):
        return {"error": "rate limited"}, 429

    intent = detect_intent(message)

    if intent == "rag":
        chunks = search(client["id"], message)
        context = build_context(chunks)
    else:
        context = ""

    response = ask_llm(context, message)

    return jsonify({
        "response": response,
        "intent": intent
    })

