from telethon import Button

def get_main_buttons(auth):
    if not auth:
        return [[Button.url("💎 Buy Premium", "https://t.me/charliespringfam")]]