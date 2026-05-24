def detect_intent(msg):
    msg = msg.lower()

    if "book" in msg:
        return "booking"

    if "price" in msg or "cost" in msg:
        return "sales"

    return "rag"
