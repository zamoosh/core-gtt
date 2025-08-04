from .imports import *


@extend_schema_serializer(
    many=False,
)
class ReadMeSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "cellphone"]
