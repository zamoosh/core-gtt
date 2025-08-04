from rest_framework.viewsets import ModelViewSet
from rest_framework import status
from rest_framework.filters import SearchFilter
from drf_spectacular.utils import (
    extend_schema,
    extend_schema_view,
    OpenApiParameter,
    OpenApiTypes,
    OpenApiExample,
)


from ...models import Platform

from .serializers import (
    ReadPlatformSerializerAdmin,
    WritePlatformSerializerAdmin,
)
from .filters import PlatformFilter

from library.drf import (
    CustomExceptionOnlyMsg,
    CustomPagination,
    CustomPaginationUser,
    CustomFilterBackend,
    CustomOrderingFilter,
    IsAdminUser,
)
