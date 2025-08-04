from .imports import *


class WritePlatformSerializerAdmin(serializers.Serializer):
    name_en = serializers.CharField(trim_whitespace=True)
    name_fa = serializers.CharField(trim_whitespace=True, allow_null=True)

    def to_representation(self, instance: Platform):
        ret = {}
        match self.context["view"].action:
            case "create":
                ret["msg"] = "پلتفرم با موفقیت ساخته شد"
            case "update" | "partial_update":
                ret["msg"] = "پلتفرم با موفقیت بروزرسانی شد"
        return ret

    def update(self, instance: Platform, validated_data: dict):
        try:
            instance.name_en = validated_data["name_en"]
            instance.name_fa = validated_data["name_fa"]
            instance.save(update_fields=["name_en", "name_fa", "updated_at"])
            return instance
        except Exception as e:
            raise CustomExceptionOnlyMsg(str(e), status.HTTP_400_BAD_REQUEST)

    def create(self, validated_data: dict):
        try:
            instance = Platform()
            instance.name_en = validated_data["name_en"]
            instance.name_fa = validated_data["name_fa"]
            instance.save()
            return instance
        except Exception as e:
            print(e)
            raise CustomExceptionOnlyMsg(str(e), status.HTTP_400_BAD_REQUEST)

    def validate_name_en(self, value):
        queryset = Platform.objects.filter(deleted_at=None, name_en=value)
        if self.instance is not None:
            queryset = queryset.exclude(id=self.instance.id)
        if queryset.exists():
            raise CustomExceptionOnlyMsg("از قبل پلتفرمی با این نام وجود دارد", status.HTTP_400_BAD_REQUEST)
        return value
