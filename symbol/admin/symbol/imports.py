from rest_framework.decorators import action
from rest_framework.viewsets import GenericViewSet
from rest_framework import mixins
from rest_framework import status
from rest_framework.filters import SearchFilter
from rest_framework.response import Response
from drf_spectacular.utils import (
    extend_schema,
    extend_schema_view,
    OpenApiResponse,
    OpenApiParameter,
    OpenApiTypes,
    OpenApiExample,
)
from loguru import logger


from user.models import User
from ...models import Symbol
from client.models import Client

from .serializers import (
    ReadListSymbolSerializerAdmin,
    ReadTickSymbolSerializerAdmin,
    ReadTickTimeBasedSymbolSerializerAdmin,
    WriteTickQuerySymbolSerializerAdmin,
    ReadRetrieveSymbolSerializerAdmin,
    WriteUpdateSymbolSerializerAdmin,
    WriteTickTimeBasedQuerySymbolSerializerAdmin,
)
from .filters import SymbolFilter

from db.mongo.sync_mode import get_mongo
from db.mongo.collections import Datapool
from db.mongo.models.tick import MongoTick

from library.drf import (
    CustomExceptionOnlyMsg,
    CustomPagination,
    CustomPaginationUser,
    CustomFilterBackend,
    CustomOrderingFilter,
    IsAdminUser,
    paginated_response_serializer,
    paginated_time_response_serializer,
)
from library.drf.api_list_pagination_mongo import (
    ALPMongo,
    ALPMongoTimeBases,
)

import copy
import datetime
import pytz
import math
from typing import Optional
