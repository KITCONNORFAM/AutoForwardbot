from telethon import TelegramClient, errors
from config import AUTHORIZED_USERS_FILE, SESSIONS_DIR
import os
from utils.logger import log

class AuthManager:
    def __init__(self, bot):
        self.bot = bot
        self.authorized_users = self.load_authorized_users()

    def load_authorized_users(self):
        if not os.path.exists(AUTHORIZED_USERS_FILE):
            return set()
        with open(AUTHORIZED_USERS_FILE, "r") as f:
            return set(line.strip() for line in f if line.strip().isdigit())

    def save_authorized_users(self):
        with open(AUTHORIZED_USERS_FILE, "w") as f:
            for user_id in self.authorized_users:
                f.write(f"{user_id}\n")

    def is_authorized(self, user_id: int) -> bool:
        return str(user_id) in self.authorized_users

    def authorize_user(self, user_id: int):
        self.authorized_users.add(str(user_id))
        self.save_authorized_users()
        log(f"User {user_id} authorized.")

    def deauthorize_user(self, user_id: int):
        self.authorized_users.discard(str(user_id))
        self.save_authorized_users()
        log(f"User {user_id} deauthorized.")

    async def login_user(self, phone_number: str):
        session_file = os.path.join(SESSIONS_DIR, f"{phone_number}.session")
        client = TelegramClient(session_file, self.bot.api_id, self.bot.api_hash)
        await client.connect()
        if not await client.is_user_authorized():
            try:
                sent_code = await client.send_code_request(phone_number)
                code = input(f"Enter OTP for {phone_number}: ")
                try:
                    await client.sign_in(phone_number, code)
                except errors.SessionPasswordNeededError:
                    password = input(f"2FA enabled. Enter password for {phone_number}: ")
                    await client.sign_in(password=password)
                log(f"User {phone_number} logged in successfully.")
            except Exception as e:
                log(f"Login failed for {phone_number}: {str(e)}")
                return None
        return client