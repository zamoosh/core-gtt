from .imports import *


class WriteStandardSymbolSerializerAdmin(serializers.Serializer):
    code = serializers.CharField(trim_whitespace=True)
    name_en = serializers.CharField(trim_whitespace=True)
    name_fa = serializers.CharField(trim_whitespace=True, allow_null=True)
    other_names = serializers.ListField(child=serializers.CharField(), default=[])
    logo_urls = serializers.ListField(child=serializers.CharField(), default=[])

    def to_representation(self, instance: StandardSymbol):
        ret = super().to_representation(instance)
        match self.context["view"].action:
            case "create":
                ret["msg"] = "نماد استاندارد با موفقیت ساخته شد"
            case "update" | "partial_update":
                ret["msg"] = "نماد استاندارد با موفقیت بروزرسانی شد"
        return ret

    def update(self, instance: StandardSymbol, validated_data: dict):
        try:
            instance.code = validated_data["code"]
            instance.name_en = validated_data["name_en"]
            instance.name_fa = validated_data["name_fa"]
            instance.other_names = validated_data["other_names"]
            instance.logo_urls = validated_data["logo_urls"]
            instance.save()
            return instance
        except Exception as e:
            raise CustomExceptionOnlyMsg(str(e), status.HTTP_400_BAD_REQUEST)

    def create(self, validated_data: dict):
        try:
            instance = StandardSymbol()
            instance.code = validated_data["code"]
            instance.name_en = validated_data["name_en"]
            instance.name_fa = validated_data["name_fa"]
            instance.other_names = validated_data["other_names"]
            instance.logo_urls = validated_data["logo_urls"]
            instance.save()
            return instance
        except Exception as e:
            raise CustomExceptionOnlyMsg(str(e), status.HTTP_400_BAD_REQUEST)

    def validate_code(self, value):
        queryset = StandardSymbol.objects.filter(code__iexact=value)
        if self.instance is not None:
            queryset = queryset.exclude(id=self.instance.id)
        if queryset.exists():
            raise CustomExceptionOnlyMsg("از قبل نماد استانداردی با این نام وجود دارد", status.HTTP_400_BAD_REQUEST)
        return value
