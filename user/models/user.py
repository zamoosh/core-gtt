from django.contrib.auth.models import AbstractUser
from django.db import models

from ..enum import (
    UserConnectionStatus,
    UserType,
)

from library.ISODate import ISODATE_FORMAT
from base_model import BaseModel

import pytz
import datetime

Err = bool


class User(AbstractUser, BaseModel):
    cellphone = models.CharField(max_length=150)
    email = models.EmailField(null=True)
    email_verified = models.BooleanField(default=False)

    first_name = models.CharField(max_length=100, null=True)
    last_name = models.CharField(max_length=100, null=True)

    REQUIRED_FIELDS = ["cellphone"]

    class Meta(BaseModel.Meta):
        constraints = [
            models.UniqueConstraint(fields=["cellphone"], name="user_cellphone_unique"),
        ]
        indexes = [
            models.Index(fields=["cellphone"], name="user_cellphone_idx"),
            models.Index(fields=["deleted_at"], name="user_deleted_at_idx"),
        ]

    def save(self, *args, **kwargs) -> None:
        """
        This save method do extra thing to User:
        1- If there is no id for user, cellphone would be username.
        """

        if not self.pk:
            self.username = self.cellphone
        super(User, self).save(*args, **kwargs)

        return

    def delete(self, using=None, keep_parents=False) -> None:
        now = datetime.datetime.now(tz=pytz.utc)

        self.deleted_at = now
        self.username = f"deleted_at {self.pk}-{self.username}-{now.strftime(ISODATE_FORMAT)}"
        self.is_active = False
        self.is_superuser = False
        self.save(update_fields=["deleted_at", "is_active", "is_superuser", "username"])

        return

    def is_root(self):
        return self.is_superuser and self.is_staff

    def get_full_name(self) -> str:
        if hasattr(self, "full_name"):
            full_name = str(getattr(self, "full_name"))
            if full_name.isspace():
                return ""
        full_name = super().get_full_name().replace("None", "")
        if full_name.isspace():
            full_name = str()
        return full_name
