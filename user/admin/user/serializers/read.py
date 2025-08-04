from .imports import *


# === DEPENDANT SERIALIZERS === #
# === DEPENDANT SERIALIZERS === #
class ReadUserSerializerAdmin(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "cellphone",
            "first_name",
            "last_name",
            "full_name",
        ]

    full_name = serializers.SerializerMethodField()

    def get_full_name(self, obj: User) -> str:
        return obj.get_full_name()


class ReadUserTypeSerializerAdmin(serializers.Serializer):
    name = serializers.CharField()
    value = serializers.CharField()


class ReadForexUserSerializerAdmin(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username"]
