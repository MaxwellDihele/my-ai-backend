from supabase import create_client
import os

sb = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))

def get_client(api_key):
    return sb.table("clients") \
        .select("*") \
        .eq("api_key", api_key) \
        .single() \
        .execute().data
