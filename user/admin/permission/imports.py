from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework import status
from rest_framework.viewsets import ReadOnlyModelViewSet
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework.decorators import action
from drf_spectacular.utils import extend_schema
from django.db.models import Prefetch
from django.contrib.auth.models import Group, Permission
from django_filters.rest_framework import DjangoFilterBackend

from user.models import User

from colorful_logging import c_print
from library.drf.drf_filters import CustomOrderingFilter, CustomPagination
from library.drf.drf_exception import CustomException
from library.update_db_sequence import (
    update_sequence_by_model,
    update_sequence_by_table,
)

from ..serializers.permission_serializer import (
    ReadGroupSerializer,
    WriteGroupSerializer,
    ReadPermissionSerializer,
)

SWAGGER_TAGS = ["Permissions"]
