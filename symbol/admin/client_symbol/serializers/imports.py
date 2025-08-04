from rest_framework import serializers
from rest_framework import status

from client.models import Client
from ....models import (
    StandardSymbol,
    Symbol,
)

from library.drf import CustomExceptionOnlyMsg
