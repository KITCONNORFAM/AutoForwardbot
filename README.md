🚀 AutoForwardBot – Advanced Telegram Broadcast System

A powerful Telegram Bot that allows authorized users to control their own Telegram accounts and automatically broadcast messages (text, media, links, commands) to multiple groups and channels with full control over delay, duration, and repetition.

Designed for premium automation, marketing, and community management.

✨ Features

🔐 OTP + 2FA Login System

👑 Owner Authorization Panel

📢 Auto Broadcast (Text, Media, Links, Commands)

⏱ Custom Delay & Duration

🔁 Repeat Count / Forever Mode

➕ Add / Remove Groups & Channels

🎛 Button-Based UI

📊 Activity Logs

💎 Premium Access System

🛡 Secure & Session-Based

📁 Project Structure
AutoForwardBot/
│
├── main.py
├── config.py
├── requirements.txt
├── authorized_users.txt
├── sessions/
│
└── utils/
    ├── auth.py
    ├── broadcast.py
    ├── gc_manager.py
    ├── logger.py
    └── ui.py

⚙️ Installation
1️⃣ Clone the Repo
git clone https://github.com/yourusername/AutoForwardBot.git
cd AutoForwardBot

2️⃣ Install Requirements
pip install -r requirements.txt

3️⃣ Setup config.py

Fill in:

API_ID = 
API_HASH = ""
BOT_TOKEN = ""

BOT_OWNER = "charliespringfam"
BOT_OWNER_ID = 8394716210

4️⃣ Run the Bot
python main.py

🧑‍💻 How It Works
🔑 Step 1 – Start Bot
/start


If not authorized → Buy Premium
If authorized → Access granted

👑 Step 2 – Owner Authorizes User
/auth <user_id>

📱 Step 3 – User Login via OTP
/login
+977XXXXXXXXX
/otp 12345
/password your2FApassword

➕ Step 4 – Add Groups / Channels
/add -100xxxxxxxxx

✍ Step 5 – Set Message
/setmsg Hello everyone 🚀

📢 Step 6 – Start Broadcast
/broadcast <delay> <count>


Examples:

Command	Meaning
/broadcast 10 5	Every 10 sec, 5 times
/broadcast 60 forever	Every 1 min, unlimited
/broadcast 30 120	For 1 hour
⏹ Stop Broadcast
/stop

🛡 Security

Sessions stored locally

No password logging

Owner-only authorization

User activity isolation

💎 Premium System

Unauthorized users see:

🚫 Access denied.
Buy premium: @charliespringfam

Only authorized users can use the system.

📜 Disclaimer

This bot is for educational & automation purposes only.
The developer is not responsible for misuse.

👑 Owner

Telegram: @charliespringfam
Role: Supreme Admin

⚡ Want More Features?

Auto Filter

Music Bot

AI Replies

Web Panel

Admin Dashboard

Anti-Spam

Multi-Account Control

Just say:

"Upgrade to PRO MODE" 😎🔥

If you want, I can also give:

✅ GitHub Repo Setup
✅ Deployment Guide (VPS)
✅ BotFather Setup
✅ Monetization System
✅ Admin Panel
✅ UI Design

Bas bol: NEXT 💪🔥