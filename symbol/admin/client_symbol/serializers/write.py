from .imports import *


class WriteCreateClientSymbolSerializerAdmin(serializers.Serializer):
    standard_symbol = serializers.IntegerField(allow_null=True)
    name = serializers.CharField(trim_whitespace=True)

    def to_representation(self, instance: Symbol):
        ret = {}
        match self.context["view"].action:
            case "create":
                ret["msg"] = "نماد با موفقیت ساخته شد"
            case "update" | "partial_update":
                ret["msg"] = "نماد با موفقیت ساخته شد"
        return ret

    def create(self, validated_data):
        try:
            instance = Symbol()
            instance.client_id = self.context["view"].kwargs["client_id"]
            instance.standard_symbol_id = validated_data["standard_symbol"]
            instance.name = validated_data["name"]
            instance.save()
            return instance
        except Exception as e:
            raise CustomExceptionOnlyMsg(str(e), status.HTTP_424_FAILED_DEPENDENCY)

    def validate(self, attrs: dict):
        if Symbol.objects.filter(
            deleted_at=None,
            standard_symbol_id=attrs["standard_symbol"],
            client_id=self.context["view"].kwargs["client_id"],
            name=attrs["name"],
        ).exists():
            raise CustomExceptionOnlyMsg("این کلاینت از قبل نمادی با نام وارد شده، دارد", status.HTTP_400_BAD_REQUEST)
        return attrs

    def validate_standard_symbol(self, value):
        if value is not None:
            if not StandardSymbol.objects.filter(deleted_at=None, id=value).exists():
                raise CustomExceptionOnlyMsg("نماد استاندارد یافت نشد", status.HTTP_400_BAD_REQUEST)
        return value


class WriteUpdateClientSymbolSerializerAdmin(serializers.Serializer):
    standard_symbol = serializers.IntegerField(allow_null=True)

    def to_representation(self, instance: Symbol):
        ret = {}
        match self.context["view"].action:
            case "create":
                ret["msg"] = "نماد با موفقیت بروزرسانی شد"
            case "update" | "partial_update":
                ret["msg"] = "نماد با موفقیت بروزرسانی شد"
        return ret

    def update(self, instance: Symbol, validated_data: dict):
        try:
            instance.standard_symbol_id = validated_data["standard_symbol"]
            instance.save(update_fields=["standard_symbol_id", "updated_at"])
            return instance
        except Exception as e:
            raise CustomExceptionOnlyMsg(str(e), status.HTTP_400_BAD_REQUEST)

    def validate_symbol(self, value):
        if not Symbol.objects.filter(id=value).exists():
            raise CustomExceptionOnlyMsg("نماد استاندارد یافت نشد", status.HTTP_400_BAD_REQUEST)
        return value
