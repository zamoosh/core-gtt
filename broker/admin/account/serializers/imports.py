from rest_framework import serializers
from rest_framework import status

from ....models import (
    Broker,
    Account,
    Platform,
)


from library.drf import CustomExceptionOnlyMsg
