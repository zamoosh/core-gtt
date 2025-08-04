from django.contrib.auth import authenticate
from django.db import transaction
from rest_framework import serializers
from rest_framework import status
from drf_spectacular.utils import (
    extend_schema_serializer,
    OpenApiExample,
)

from loguru import logger

from rest_framework_simplejwt.tokens import (
    RefreshToken,
)


from ....models import User

from library.drf import CustomExceptionOnlyMsg

import re
import datetime
import pytz
