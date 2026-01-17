import os
import asyncio
import logging
from telethon import TelegramClient, events
from config import Config
from auth import is_auth
from broadcaster import broadcast
from groups import add_group, remove_group, show_groups
from delay import update_delay
from start_panel import start_msg
from stats import get_user_stats

# -----------------------------
# FILL YOUR TELEGRAM API CREDENTIALS
# -----------------------------
API_ID = YOUR_API_ID           # replace with your API_ID
API_HASH = "YOUR_API_HASH"     # replace with your API_HASH

# -----------------------------
# Create folders if not exist
# -----------------------------
os.makedirs("sessions", exist_ok=True)
os.makedirs("logs", exist_ok=True)

# -----------------------------
# Logging setup
# -----------------------------
logging.basicConfig(filename=Config.LOG_FILE, level=logging.INFO)

# -----------------------------
# Create Telegram client
# -----------------------------
client = TelegramClient("sessions/owner", API_ID, API_HASH)

# -----------------------------
# Event handler for all messages
# -----------------------------
@client.on(events.NewMessage)
async def handler(e):
    uid = e.sender_id

    # /start panel
    if e.text and e.text.startswith("/start"):
        txt, btn = start_msg(uid)
        return await e.reply(txt, buttons=btn)

    # Owner broadcasts everything
    if uid in Config.OWNER_IDS:
        return await broadcast(client, e)

    # Check if user is authorized
    ok, err = is_auth(uid)
    if not ok:
        return await e.reply(err)

    # -----------------------------
    # USER COMMANDS
    # -----------------------------

    if e.text == "/addgc":
        return await e.reply(add_group(uid, e.chat_id))

    if e.text == "/rmgc":
        return await e.reply(remove_group(uid, e.chat_id))

    if e.text == "/listgc":
        return await e.reply(show_groups(uid))

    if e.text.startswith("/delay"):
        try:
            sec = int(e.text.split()[1])
            return await e.reply(update_delay(uid, sec))
        except Exception:
            return await e.reply("❌ Usage: /delay <seconds> (1-60)")

    if e.text == "/stats":
        stats_text = get_user_stats(uid)
        return await e.reply(stats_text)

# -----------------------------
# Run the bot
# -----------------------------
async def main():
    await client.start()
    print("🔥 Premium Broadcast Bot Running")
    await client.run_until_disconnected()

if __name__ == "__main__":
    asyncio.run(main())

    