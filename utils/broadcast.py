import asyncio
from telethon import errors
from utils.logger import log

class BroadcastManager:
    def __init__(self, client):
        self.client = client
        self.active_broadcasts = {}

    async def send_message(self, user_client, gc_id, content):
        try:
            if isinstance(content, dict):
                if content.get("forward_from"):
                    await user_client.forward_messages(gc_id, content["forward_from"])
                else:
                    await user_client.send_file(gc_id, content.get("media"), caption=content.get("caption", ""))
            else:
                await user_client.send_message(gc_id, content)
            log(f"Message sent to {gc_id}")
        except errors.FloodWaitError as e:
            log(f"Flood wait {e.seconds}s. Pausing...")
            await asyncio.sleep(e.seconds)
            await self.send_message(user_client, gc_id, content)
        except Exception as e:
            log(f"Broadcast failed to {gc_id}: {str(e)}")

    async def broadcast(self, user_id, user_client, gc_ids, content, interval: int):
        async def loop():
            while True:
                for gc in gc_ids:
                    await self.send_message(user_client, gc, content)
                await asyncio.sleep(interval)

        if user_id in self.active_broadcasts:
            self.stop_broadcast(user_id)

        task = asyncio.create_task(loop())
        self.active_broadcasts[user_id] = task
        log(f"Broadcast started for user {user_id}")

    def stop_broadcast(self, user_id):
        task = self.active_broadcasts.get(user_id)
        if task:
            task.cancel()
            del self.active_broadcasts[user_id]
            log(f"Broadcast stopped for user {user_id}")

    def stop_all(self):
        for user_id, task in list(self.active_broadcasts.items()):
            task.cancel()
            log(f"Broadcast stopped for user {user_id}")
        self.active_broadcasts.clear()

    def list_active_broadcasts(self):
        return list(self.active_broadcasts.keys())