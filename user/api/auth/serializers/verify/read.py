from .imports import *
from ..user import ReadUserSerializer


class ReadVerifySerializer(ReadUserSerializer):
    """
    This class is only used for swagger schema
    Inherit `ReadUserSerializer` and add some extra fields to it
    """

    access = serializers.CharField()
    msg = serializers.CharField()
