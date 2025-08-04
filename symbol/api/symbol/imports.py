from django.db import connection, reset_queries
from rest_framework.viewsets import GenericViewSet
from rest_framework import mixins
from rest_framework import status
from rest_framework.filters import SearchFilter
from drf_spectacular.utils import (
    extend_schema,
    extend_schema_view,
    OpenApiResponse,
    OpenApiParameter,
    OpenApiTypes,
    OpenApiExample,
)
from loguru import logger


from ...models import Symbol

from .serializers import (
    ReadListSymbolSerializer,
)
from .filters import SymbolFilter

from db.mongo.sync_mode import get_mongo
from db.mongo.collections import Datapool

from library.drf import (
    CustomExceptionOnlyMsg,
    CustomPagination,
    CustomPaginationUser,
    CustomFilterBackend,
    CustomOrderingFilter,
    AllowAny,
    paginated_response_serializer,
)

import copy
import datetime
import pytz
import math
from typing import Optional
