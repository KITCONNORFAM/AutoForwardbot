from telethon import Button

def get_main_buttons(authorized=True):
    if authorized:
        return [
            [Button.inline("Add GC", b"add_gc"), Button.inline("List GCs", b"list_gc")],
            [Button.inline("Broadcast", b"broadcast"), Button.inline("Stop Broadcast", b"stop_broadcast")],
            [Button.inline("Help", b"help")]
        ]
    else:
        return [[Button.url("Contact Owner", url="https://t.me/charliespringfam")]]