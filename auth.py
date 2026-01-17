import time
from database import get_user

def is_auth(uid):
    u = get_user(uid)
    if not u:
        return False, "❌ Not authorized. Buy premium @atharvasharmafam1"
    _, start, end, _ = u
    if start <= time.time() <= end:
        return True, None
    return False, "❌ Subscription expired. Renew @atharvasharmafam1"