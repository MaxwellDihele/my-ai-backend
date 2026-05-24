def build_context(chunks):
    return "\n".join([c["content"] for c in chunks])
