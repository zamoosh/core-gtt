from .imports import *


class ReadMeSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "id",
            "first_name",
            "last_name",
            "email",
            "email_verified",
            "gender",
            "cellphone",
            "full_name",
        ]

    full_name = serializers.SerializerMethodField()

    def get_full_name(self, obj: User) -> str:
        return obj.get_full_name()
