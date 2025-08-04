from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.settings import api_settings
from rest_framework_simplejwt.utils import get_md5_hash_password

from client.models import Client


class CustomClientRefreshToken(RefreshToken):
    """
    This class is to authenticate `Client`.
    The created token is not allowed to perform ANY API YET (2025-06-11).
    """

    @classmethod
    def for_user(cls, user: Client):
        """
        Returns an authorization token for the given user that will be provided
        after authenticating the user's credentials.
        """
        user_id = user.username
        if not isinstance(user_id, int):
            user_id = str(user_id)

        token = cls()
        token["user_id"] = user_id

        if api_settings.CHECK_REVOKE_TOKEN:
            token[api_settings.REVOKE_TOKEN_CLAIM] = get_md5_hash_password(user.password)

        return token
