from rest_framework.viewsets import GenericViewSet
from rest_framework import mixins
from rest_framework import status
from rest_framework.filters import SearchFilter
from drf_spectacular.utils import (
    extend_schema,
    extend_schema_view,
    OpenApiResponse,
    OpenApiParameter,
    OpenApiExample,
    OpenApiTypes,
)

from user.models import User
from ...models import Symbol
from client.models import Client

from .serializers import (
    ReadSymbolSerializer,
)
from .filters import ClientSymbolFilter

from library.drf import (
    CustomExceptionOnlyMsg,
    CustomPagination,
    CustomPaginationUser,
    CustomFilterBackend,
    CustomOrderingFilter,
    IsAuthenticated,
)
