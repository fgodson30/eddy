from django.contrib.auth import get_user_model

from config import celery_app
from edward_donohue.users.models import TradingPool

User = get_user_model()


@celery_app.task()
def get_users_count():
    """A pointless Celery task to demonstrate usage."""
    return User.objects.count()

