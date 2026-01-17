from database import add_gc, remove_gc, list_gcs, gc_count
from config import Config

def add_group(uid, chat):
    if gc_count(uid) >= Config.MAX_GC:
        return "❌ Max 100 groups allowed"
    add_gc(uid, chat)
    return "✅ Group added"

def remove_group(uid, chat):
    remove_gc(uid, chat)
    return "✅ Group removed"

def show_groups(uid):
    g = list_gcs(uid)
    return "\n".join(map(str, g)) if g else "No groups added"