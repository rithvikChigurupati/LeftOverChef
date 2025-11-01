from .models import MessageEntry


def unread_message_count(request):
    """Add unread message count to template context"""
    if request.user.is_authenticated:
        unread_count = MessageEntry.get_unread_count(request.user)
        return {'unread_message_count': unread_count}
    return {'unread_message_count': 0}

