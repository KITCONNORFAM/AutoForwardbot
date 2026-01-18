import asyncio
from utils.logger import log

class BroadcastManager:
    def __init__(self):
        self.tasks = {}

    async def send(self, client, chat_id, content):
        try:
            if content.get("media"):
                await client.send_file(chat_id, content["media"], caption=content["text"])
            else:
                await client.send_message(chat_id, content["text"])
            log(f"Sent to {chat_id}")
        except Exception as e:
            log(f"Failed {chat_id}: {e}")

    async def start(self, user_id, client, targets, content, delay, count):
        async def loop():
            sent = 0
            while count == "forever" or sent < count:
                for t in targets:
                    await self.send(client, t, content)
                sent += 1
                await asyncio.sleep(delay)

        task = asyncio.create_task(loop())
        self.tasks[user_id] = task

    def stop(self, user_id):
        if user_id in self.tasks:
            self.tasks[user_id].cancel()
            del self.tasks[user_id]