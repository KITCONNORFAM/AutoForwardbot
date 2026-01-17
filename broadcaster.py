import asyncio, logging
from telethon.errors import FloodWaitError
from database import all_groups, get_user

log = logging.getLogger(__name__)

async def broadcast(client, event):
    content = event.message
    groups = all_groups()

    for uid, chat_id in groups:
        user = get_user(uid)
        if not user:
            continue

        delay = user[3]

        try:
            await client.send_message(
                chat_id,
                content if content.text else None,
                file=content.media
            )
            await asyncio.sleep(delay)

        except FloodWaitError as e:
            await asyncio.sleep(e.seconds + 1)

        except Exception as ex:
            log.error(f"{chat_id} -> {ex}")