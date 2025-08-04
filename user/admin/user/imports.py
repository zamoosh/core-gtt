from rest_framework.response import Response
from rest_framework import status
from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter
from rest_framework.decorators import action
from django.db import transaction
from django.db.models import Prefetch, F, Value, CharField
from django.db.models.functions import Concat
from drf_spectacular.utils import (
    extend_schema,
    extend_schema_view,
    OpenApiResponse,
    OpenApiParameter,
    OpenApiExample,
    OpenApiTypes,
)

from user.models import User
from user.enum import UserType
from .serializers import (
    WriteCreateUserSerializerAdmin,
    ReadUserSerializerAdmin,
    ReadUserTypeSerializerAdmin,
    ReadForexUserSerializerAdmin,
)
from .filters import UserFilter

from library.drf import (
    CustomPaginationUser,
    CustomFilterBackend,
    CustomOrderingFilter,
    CustomExceptionOnlyMsg,
)
from library.drf.drf_permissions import IsAdminUser

import datetime
import pytz
