from telethon import Button
from auth import is_auth
from config import Config

def start_msg(uid):
    ok, err = is_auth(uid)
    if ok:
        return (
            f"🔥 Premium Broadcast Bot\n\n"
            f"• Unlimited groups (100)\n"
            f"• Commands + Media broadcast\n"
            f"• User-controlled delay\n\n"
            f"Credits: {Config.CREDIT}",
            [
                [Button.inline("Add to Group", b"add")],
                [Button.url("Owner", "https://t.me/atharvasharmafam1")]
            ]
        )
    else:
        return err, [[Button.url("Buy Premium", "https://t.me/atharvasharmafam1")]]