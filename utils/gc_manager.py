from telethon import errors
from utils.logger import log

class GCManager:
    def __init__(self, client):
        self.client = client
        self.user_gcs = {}  # {user_id: set(gc_ids)}

    def add_gc(self, user_id: int, gc_id: int):
        self.user_gcs.setdefault(user_id, set()).add(gc_id)
        log(f"User {user_id} added GC {gc_id}")

    def remove_gc(self, user_id: int, gc_id: int):
        if user_id in self.user_gcs:
            self.user_gcs[user_id].discard(gc_id)
            log(f"User {user_id} removed GC {gc_id}")

    def list_gcs(self, user_id: int):
        return self.user_gcs.get(user_id, set())

    async def validate_admin(self, user_client, gc_id: int):
        try:
            participant = await user_client.get_participants(gc_id, limit=1)
            return True
        except errors.ChatAdminRequiredError:
            log(f"User is not admin in GC {gc_id}")
            return False
        except Exception as e:
            log(f"GC validation failed: {str(e)}")
            return False