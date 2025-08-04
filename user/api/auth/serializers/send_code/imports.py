from django.conf import settings
from rest_framework import serializers
from rest_framework import status

from drf_spectacular.utils import (
    extend_schema_serializer,
    OpenApiExample,
    OpenApiParameter,
    OpenApiTypes,
)

from .....models import User

from library.drf import CustomExceptionOnlyMsg
from library.redis.redis_auth import (
    RedisAuth,
    SMS_VERIFICATION,
)
