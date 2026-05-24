from flask import Blueprint, request, jsonify
from core.auth import authenticate
from services.ingestion import ingest

ingest_bp = Blueprint("ingest", __name__)

@ingest_bp.route("/", methods=["POST"])
def ingest_route():

    data = request.json
    client = authenticate(data["api_key"])

    if not client:
        return {"error": "unauthorized"}, 401

    ingest(client["id"], data["data"])

    return {"status": "ingested"}
