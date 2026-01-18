import os

class GCManager:
    def __init__(self):
        self.data = {}

    def add(self, user_id, gc_id):
        self.data.setdefault(user_id, set()).add(gc_id)

    def remove(self, user_id, gc_id):
        self.data.get(user_id, set()).discard(gc_id)

    def list(self, user_id):
        return list(self.data.get(user_id, []))