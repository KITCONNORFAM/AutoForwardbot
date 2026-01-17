from database import list_gcs, get_user

def get_user_stats(user_id, broadcast_count=None):
    """
    Returns a formatted stats string for the user.
    - user_id: numeric Telegram user ID
    - broadcast_count: optional, number of broadcasts sent
    """
    user = get_user(user_id)
    if not user:
        return "❌ You are not authorized. Get premium from @atharvasharmafam"

    # Groups count
    groups = list_gcs(user_id)
    num_groups = len(groups)

    msg = f"📊 **Your Stats**\n\n"
    msg += f"• Total Groups/Channels added: {num_groups}\n"
    if broadcast_count is not None:
        msg += f"• Broadcasts sent: {broadcast_count}\n"

    if num_groups > 0:
        msg += "\n**Groups/Channels:**\n"
        for g in groups:
            msg += f"- {g}\n"

    return msg