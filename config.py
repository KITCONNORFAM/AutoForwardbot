import os

API_ID = 123456             # Replace with your API_ID
API_HASH = "your_api_hash"  # Replace with your API_HASH
BOT_OWNER = "charliespringfam"

DEFAULT_INTERVAL = 10  # seconds

LOG_FILE = "broadcast_logs.txt"
AUTHORIZED_USERS_FILE = "authorized_users.txt"
SESSIONS_DIR = "sessions"

if not os.path.exists(SESSIONS_DIR):
    os.mkdir(SESSIONS_DIR)