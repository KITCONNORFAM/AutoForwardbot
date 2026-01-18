import asyncio
from telethon import TelegramClient, events
from config import API_ID, API_HASH, BOT_OWNER, DEFAULT_INTERVAL
from utils.auth import AuthManager
from utils.gc_manager import GCManager
from utils.broadcast import BroadcastManager
from utils.ui import get_main_buttons
from utils.logger import log
import os

if not os.path.exists("sessions"):
    os.mkdir("sessions")

bot = TelegramClient("bot_session", API_ID, API_HASH)
auth_manager = AuthManager(bot)
gc_manager = GCManager(bot)
broadcast_manager = BroadcastManager(bot)

# START
@bot.on(events.NewMessage(pattern="/start"))
async def start(event):
    user_id = event.sender_id
    if auth_manager.is_authorized(user_id):
        buttons = get_main_buttons(True)
        await event.respond(f"Welcome! You are authorized.\nOwner: @{BOT_OWNER}", buttons=buttons)
    else:
        buttons = get_main_buttons(False)
        await event.respond(f"You are not authorized.\nContact owner: @{BOT_OWNER}", buttons=buttons)

# OWNER PANEL
@bot.on(events.NewMessage(pattern="/auth"))
async def auth_user(event):
    if str(event.sender_id) != BOT_OWNER:
        await event.reply("Only owner can authorize.")
        return
    try:
        user_id = int(event.text.split()[1])
        auth_manager.authorize_user(user_id)
        await event.reply(f"User {user_id} authorized.")
    except Exception as e:
        await event.reply(f"Error: {str(e)}")

@bot.on(events.NewMessage(pattern="/deauth"))
async def deauth_user(event):
    if str(event.sender_id) != BOT_OWNER:
        await event.reply("Only owner can deauthorize.")
        return
    try:
        user_id = int(event.text.split()[1])
        auth_manager.deauthorize_user(user_id)
        await event.reply(f"User {user_id} deauthorized.")
    except Exception as e:
        await event.reply(f"Error: {str(e)}")

@bot.on(events.NewMessage(pattern="/broadcasts"))
async def view_broadcasts(event):
    if str(event.sender_id) != BOT_OWNER:
        await event.reply("Only owner can view active broadcasts.")
        return
    active = broadcast_manager.list_active_broadcasts()
    await event.reply(f"Active broadcasts: {active if active else 'None'}")

@bot.on(events.NewMessage(pattern="/stopall"))
async def stop_all(event):
    if str(event.sender_id) != BOT_OWNER:
        await event.reply("Only owner can stop all broadcasts.")
        return
    broadcast_manager.stop_all()
    await event.reply("All broadcasts stopped.")

# GC MANAGEMENT
@bot.on(events.NewMessage(pattern="/addgcs"))
async def add_gc(event):
    user_id = event.sender_id
    if not auth_manager.is_authorized(user_id):
        await event.reply("Unauthorized. Contact owner.")
        return
    try:
        gc_id = int(event.text.split()[1])
        gc_manager.add_gc(user_id, gc_id)
        await event.reply(f"GC {gc_id} added successfully.")
    except Exception as e:
        await event.reply(f"Error adding GC: {str(e)}")

@bot.on(events.NewMessage(pattern="/listgcs"))
async def list_gcs(event):
    user_id = event.sender_id
    if not auth_manager.is_authorized(user_id):
        await event.reply("Unauthorized. Contact owner.")
        return
    gcs = gc_manager.list_gcs(user_id)
    await event.reply("Your GCs:\n" + "\n".join(map(str, gcs)) if gcs else "No GCs added.")

@bot.on(events.NewMessage(pattern="/removegc"))
async def remove_gc(event):
    user_id = event.sender_id
    if not auth_manager.is_authorized(user_id):
        await event.reply("Unauthorized. Contact owner.")
        return
    try:
        gc_id = int(event.text.split()[1])
        gc_manager.remove_gc(user_id, gc_id)
        await event.reply(f"GC {gc_id} removed.")
    except Exception as e:
        await event.reply(f"Error removing GC: {str(e)}")

# BROADCAST
@bot.on(events.NewMessage(pattern="/broadcast"))
async def start_broadcast(event):
    user_id = event.sender_id
    if not auth_manager.is_authorized(user_id):
        await event.reply("Unauthorized. Contact owner.")
        return
    try:
        args = event.text.split(maxsplit=2)
        if len(args) < 3:
            await event.reply("Usage: /broadcast <interval_seconds> <message/media_path>")
            return
        interval = int(args[1])
        content = args[2]

        gcs = gc_manager.list_gcs(user_id)
        if not gcs:
            await event.reply("No GCs added. Use /addgcs first.")
            return

        user_client = await auth_manager.login_user(str(user_id))
        if user_client is None:
            await event.reply("Login failed.")
            return

        import os
        if os.path.exists(content):
            content_dict = {"media": content, "caption": ""}
        else:
            content_dict = content

        await broadcast_manager.broadcast(user_id, user_client, gcs, content_dict, interval)
        await event.reply(f"Broadcast started to {len(gcs)} GCs with interval {interval}s.")
    except Exception as e:
        await event.reply(f"Error starting broadcast: {str(e)}")

@bot.on(events.NewMessage(pattern="/stop"))
async def stop_broadcast(event):
    user_id = event.sender_id
    broadcast_manager.stop_broadcast(user_id)
    await event.reply("Broadcast stopped.")

print("Bot running… 100% multi-user broadcast ready.")
bot.start()
bot.run_until_disconnected()

