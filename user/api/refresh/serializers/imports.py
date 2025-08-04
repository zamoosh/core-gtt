from django.contrib.auth import authenticate
from rest_framework import serializers
from rest_framework import status
from drf_spectacular.utils import (
    extend_schema_serializer,
    OpenApiExample,
)


from rest_framework_simplejwt.tokens import (
    RefreshToken,
)
from rest_framework_simplejwt.exceptions import (ExpiredTokenError, TokenError,)

from ...verify.serializers.read import ReadVerifySerializer


from ....models import User

from library.drf import CustomExceptionOnlyMsg

import re
import datetime
import pytz
