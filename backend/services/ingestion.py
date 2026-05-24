from utils.json_parser import flatten_json
from utils.embeddings import embed_text
from services.supabase import sb

def ingest(client_id, data):

    chunks = flatten_json(data)

    for text in chunks:
        embedding = embed_text(text)

        sb.table("knowledge_chunks").insert({
            "client_id": client_id,
            "content": text,
            "embedding": embedding
        }).execute()
