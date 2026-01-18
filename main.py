from telethon import TelegramClient, events
from config import *
from utils.auth import AuthManager
from utils.gc_manager import GCManager
from utils.broadcast import BroadcastManager
from utils.ui import get_main_buttons
import os

if not os.path.exists(SESSIONS_DIR):
    os.mkdir(SESSIONS_DIR)

bot = TelegramClient("bot", API_ID, API_HASH).start(bot_token=BOT_TOKEN)

auth = AuthManager(bot)
gc = GCManager()
bc = BroadcastManager()

user_messages = {}

@bot.on(events.NewMessage(pattern="/start"))
async def start(event):
    if auth.is_authorized(event.sender_id):
        await event.respond("✨ Welcome! Broadcast system ready.", buttons=get_main_buttons(True))
    else:
        await event.respond("🚫 Access denied.\nBuy premium: @charliespringfam", buttons=get_main_buttons(False))

@bot.on(events.NewMessage(pattern="/auth"))
async def authorize(event):
    if event.sender_id != BOT_OWNER_ID:
        return
    uid = event.text.split()[1]
    auth.authorize(uid)
    await event.reply("✅ Authorized.")

@bot.on(events.NewMessage(pattern="/login"))
async def login(event):
    await event.reply("Send phone number:\n+977XXXXXXXXX")

@bot.on(events.NewMessage(pattern=r"^\+\d+"))
async def phone(event):
    msg = await auth.start_login(event.sender_id, event.text)
    await event.reply(msg)

@bot.on(events.NewMessage(pattern="/otp"))
async def otp(event):
    msg = await auth.submit_otp(event.sender_id, event.text.split()[1])
    await event.reply(msg)

@bot.on(events.NewMessage(pattern="/password"))
async def password(event):
    msg = await auth.submit_password(event.sender_id, event.text.split(maxsplit=1)[1])
    await event.reply(msg)

@bot.on(events.NewMessage(pattern="/add"))
async def add_gc(event):
    gc.add(event.sender_id, int(event.text.split()[1]))
    await event.reply("✅ GC Added.")

@bot.on(events.NewMessage(pattern="/setmsg"))
async def set_msg(event):
    user_messages[event.sender_id] = {"text": event.text.split(maxsplit=1)[1], "media": None}
    await event.reply("💾 Message saved.")

@bot.on(events.NewMessage(pattern="/broadcast"))
async def broadcast(event):
    delay = int(event.text.split()[1])
    count = event.text.split()[2]
    targets = gc.list(event.sender_id)

    session = list(os.listdir(SESSIONS_DIR))[0]
    client = TelegramClient(os.path.join(SESSIONS_DIR, session), API_ID, API_HASH)
    await client.connect()

    await bc.start(event.sender_id, client, targets, user_messages[event.sender_id], delay, count)
    await event.reply("🚀 Broadcast started.")

bot.run_until_disconnected()