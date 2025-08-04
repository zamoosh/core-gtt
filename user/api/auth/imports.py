from django.db.models import F, Q, Value, CharField
from django.db.models.functions import Concat
from django.contrib.auth import authenticate
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.generics import RetrieveAPIView, UpdateAPIView
from rest_framework.generics import GenericAPIView, RetrieveUpdateAPIView
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken, AccessToken
from drf_spectacular.utils import (
    extend_schema_view,
    extend_schema,
    OpenApiResponse,
    OpenApiParameter,
    OpenApiTypes,
    OpenApiExample,
)

from .serializers import (
    ReadSendCodeSerializer,
    WriteSendCodeSerializer,
    WriteValidateSendCodeSerializer,

    WriteVerifySerializer,
    ReadVerifySerializer,

    ReadMeSerializer,
    WriteMeSerializer,

    ReadUserSerializer,
)

# from ..serializers.me_serializer import ReadMyClientsSerializer, WriteMeSerializer

from user.models import User

from library.drf import (
    CustomExceptionOnlyMsg,
    IsAuthenticated,
    AllowAny,
)
from library.redis.redis_auth import (RedisAuth, SMS_VERIFICATION, )
from colorful_logging import c_print

import datetime
import re
import threading
import pytz

SWAGGER_TAGS = ["Auth"]
