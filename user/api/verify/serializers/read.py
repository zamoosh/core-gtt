from .imports import *


class ReadVerifySerializer(serializers.Serializer):
    """
    This class is only used for swagger schema
    Inherit `ReadUserSerializer` and add some extra fields to it
    """

    access = serializers.CharField()
    refresh = serializers.CharField()
