from rest_framework import serializers
from rest_framework import status
from loguru import logger

from client.models import Client
from broker.models import (
    Broker,
    Account,
)
from ....models import (
    StandardSymbol,
    Symbol,
)

from db.redis.sync_mode import get_redis
from library.drf import CustomExceptionOnlyMsg

from typing import (
    Optional,
    ClassVar,
    Final,
)
import json
import datetime
import pytz
import math
