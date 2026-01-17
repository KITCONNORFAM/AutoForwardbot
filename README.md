# Telegram Premium Broadcast Bot

> A full **owner-only, premium broadcast bot** for Telegram.  
> Broadcast commands, media, files, and messages to multiple groups per user.

---

## 🔥 Features

- Owner-only broadcast system
- Full commands support: `/ban /fban /kick /kickme /mute /unmute`
- Media & files broadcast
- Per-user sessions (string/session login)
- User-controlled delay (seconds)
- Unlimited groups per user (up to 100)
- FloodWait handling & auto retry
- Logs for monitoring & troubleshooting
- Interactive `/start` panel with buttons

---

## 📌 Commands – Users (Authorized)

| Command | Description |
|---------|------------|
| `/start` | Shows welcome or unauthorized message |
| `/addgc` | Add current group/channel |
| `/rmgc` | Remove group/channel |
| `/listgc` | Show added groups/channels |
| `/delay <seconds>` | Set broadcast delay for your groups |

## 📌 Commands – Owner Only

| Command | Description |
|---------|------------|
| Any message | Broadcasts to all user groups/channels |
| Any media/file | Broadcasts to all user groups/channels |

> Owner ka message exactly forward hota hai, including `/ban /kick /fban` etc.

---

## ⚡ Additional Features

- Multi-user session safe
- Logging for audit & stats
- Extendable: Docker, PostgreSQL, Web panel
- Credits always fixed: `@atharvasharmafam + Garv`

---

## 🛠 Installation

1. Clone repository:
```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/premium-broadcast-bot.git
cd premium-broadcast-bot
Install dependencies:

bash
Copy code
pip install -r requirements.txt
Fill credentials in bot.py:

python
Copy code
API_ID = YOUR_API_ID
API_HASH = "YOUR_API_HASH"
Set owner ID(s) in config.py.

Run the bot:

bash
Copy code
python bot.p