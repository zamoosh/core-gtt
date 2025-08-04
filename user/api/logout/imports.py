from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet
from rest_framework import mixins
from rest_framework import status

from drf_spectacular.utils import (
    extend_schema,
    OpenApiResponse,
)

from .serializer import ReadLogoutSerializer

from library.drf import AllowAny
