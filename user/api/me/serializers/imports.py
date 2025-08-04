from django.contrib.auth import authenticate
from rest_framework import serializers
from rest_framework import status
from drf_spectacular.utils import (
    extend_schema_serializer,
    OpenApiExample,
)

from colorful_logging import c_print

from rest_framework_simplejwt.tokens import (
    RefreshToken,
)


from ....models import User

from library.drf import CustomExceptionOnlyMsg

import re
import datetime
import pytz
