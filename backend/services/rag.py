from utils.embeddings import embed_text
from services.supabase import sb

def search(client_id, query):
    embedding = embed_text(query)

    return sb.rpc("match_chunks", {
        "client_id": client_id,
        "query_embedding": embedding,
        "match_count": 5
    }).execute().data
