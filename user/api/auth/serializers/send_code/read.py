from .imports import *


class ReadSendCodeSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["username", "has_password", "ttl"]

    has_password = serializers.SerializerMethodField()
    ttl = serializers.IntegerField(default=settings.VERIFICATION_CODE_EXPIRE_TIME_SECOND)

    def get_has_password(self, obj: User) -> bool:
        return bool(obj.password)
