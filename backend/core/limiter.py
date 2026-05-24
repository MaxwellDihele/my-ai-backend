import time
from config import PLAN_LIMITS

store = {}

def rate_limit(client):
    now = time.time()
    cid = client["id"]
    plan = client["plan"]

    limit = PLAN_LIMITS.get(plan, 30)

    if cid not in store:
        store[cid] = []

    store[cid] = [t for t in store[cid] if now - t < 60]

    if len(store[cid]) >= limit:
        return False

    store[cid].append(now)
    return True
