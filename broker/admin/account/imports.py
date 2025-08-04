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


from ...models import (Broker, Account, )

from .serializers import (
    ReadAccountSerializerAdmin,
    WriteAccountSerializerAdmin,
)
from .filters import AccountFilter

from library.drf import (
    CustomExceptionOnlyMsg,
    CustomPagination,
    CustomPaginationUser,
    CustomFilterBackend,
    CustomOrderingFilter,
    IsAdminUser,
)
