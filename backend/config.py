import os

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

MAX_TOKENS = 600

PLAN_LIMITS = {
    "starter": 30,
    "growth": 60,
    "pro": 200
}
