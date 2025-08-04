from rest_framework.response import Response
from rest_framework import status
from rest_framework import mixins
from rest_framework.viewsets import GenericViewSet
from django.db.models.functions import Concat
from asgiref.sync import async_to_sync

from drf_spectacular.utils import (
    extend_schema,
    OpenApiResponse,
)

from ...models import User

from .serializers import ReadUserReportSerializerAdmin

from library.drf.drf_permissions import IsAdminUser
from library.drf import CustomExceptionOnlyMsg

import datetime
import pytz
