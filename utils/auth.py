from telethon import TelegramClient, errors
import os
from config import SESSIONS_DIR, AUTHORIZED_USERS_FILE
from utils.logger import log

class AuthManager:
    def __init__(self, bot):
        self.bot = bot
        self.authorized_users = self.load_users()
        self.pending = {}

    def load_users(self):
        if not os.path.exists(AUTHORIZED_USERS_FILE):
            return set()
        with open(AUTHORIZED_USERS_FILE) as f:
            return set(line.strip() for line in f)

    def save_users(self):
        with open(AUTHORIZED_USERS_FILE, "w") as f:
            for uid in self.authorized_users:
                f.write(uid + "\n")

    def is_authorized(self, user_id):
        return str(user_id) in self.authorized_users

    def authorize(self, user_id):
        self.authorized_users.add(str(user_id))
        self.save_users()

    def deauthorize(self, user_id):
        self.authorized_users.discard(str(user_id))
        self.save_users()

    async def start_login(self, user_id, phone):
        session = os.path.join(SESSIONS_DIR, f"{phone}.session")
        client = TelegramClient(session, self.bot.api_id, self.bot.api_hash)
        await client.connect()

        try:
            await client.send_code_request(phone)
            self.pending[user_id] = {"client": client, "phone": phone}
            return "📩 OTP sent. Use:\n/otp <code>"
        except Exception as e:
            return f"❌ Login error: {e}"

    async def submit_otp(self, user_id, code):
        data = self.pending.get(user_id)
        if not data:
            return "❌ No active login session."

        try:
            await data["client"].sign_in(data["phone"], code)
            del self.pending[user_id]
            return "✅ Login successful!"
        except errors.SessionPasswordNeededError:
            return "🔐 2FA enabled. Use:\n/password <your_password>"
        except Exception as e:
            return f"❌ OTP error: {e}"

    async def submit_password(self, user_id, password):
        data = self.pending.get(user_id)
        try:
            await data["client"].sign_in(password=password)
            del self.pending[user_id]
            return "✅ 2FA login successful!"
        except Exception as e:
            return f"❌ Password error: {e}"