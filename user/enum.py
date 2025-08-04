from django.db import models
from django.utils.translation import gettext_lazy as _

class UserConnectionStatus(models.TextChoices):
    ONLINE = "ONLINE", _("Online")
    OFFLINE = "OFFLINE", _("Offline")

class UserType(models.TextChoices):
    NORMAL = "NORMAL", _("Normal")
    EXTENSION = "EXTENSION", _("Extension")
    FOREX = "FOREX", _("Forex")
