from services.supabase import get_client

def authenticate(api_key):
    client = get_client(api_key)
    if not client:
        return None
    return client
