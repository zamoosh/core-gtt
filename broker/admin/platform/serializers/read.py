from .imports import *


class ReadPlatformSerializerAdmin(serializers.ModelSerializer):
    class Meta:
        model = Platform
        fields = ["id", "name_en", "name_fa"]
