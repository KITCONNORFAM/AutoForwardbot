from database import set_delay

def update_delay(uid, seconds):
    if seconds < 1 or seconds > 60:
        return "❌ Delay must be between 1–60 sec"
    set_delay(uid, seconds)
    return f"✅ Delay set to {seconds}s"