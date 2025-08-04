from .imports import *


class WriteSymbolSerializer(serializers.Serializer):
    standard_symbol = serializers.IntegerField()

    def to_representation(self, instance: Symbol):
        ret = super().to_representation(instance)
        match self.context["view"].action:
            case "create":
                ret["msg"] = "نماد با موفقیت ساخته شد"
            case "update" | "partial_update":
                ret["msg"] = "نماد با موفقیت بروزرسانی شد"
        return ret

    def update(self, instance: Symbol, validated_data: dict):
        try:
            instance.symbol_id = validated_data["standard_symbol"]
            instance.save(update_fields=["standard_symbol", "updated_at"])
            return instance
        except Exception as e:
            raise CustomExceptionOnlyMsg(str(e), status.HTTP_400_BAD_REQUEST)

    def validate_symbol(self, value):
        if not Symbol.objects.filter(id=value).exists():
            raise CustomExceptionOnlyMsg("نماد استاندارد یافت نشد", status.HTTP_400_BAD_REQUEST)
        return value
