from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class UsersConfig(AppConfig):
    name = "edward_donohue.users"
    verbose_name = _("Users")

    def ready(self):
        try:
            import edward_donohue.users.signals  # noqa: F401
        except ImportError:
            pass
