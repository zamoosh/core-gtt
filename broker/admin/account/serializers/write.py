from .imports import *


class WriteAccountSerializerAdmin(serializers.Serializer):
    broker = serializers.IntegerField()
    platform = serializers.IntegerField()
    published_at = serializers.DateTimeField(allow_null=True)
    name_en = serializers.CharField(trim_whitespace=True)
    name_fa = serializers.CharField(trim_whitespace=True)

    def to_representation(self, instance: Account):
        ret = {}
        match self.context["view"].action:
            case "create":
                ret["msg"] = "حساب با موفقیت ساخته شد"
            case "update" | "partial_update":
                ret["msg"] = "حساب با موفقیت بروزرسانی شد"
        return ret

    def update(self, instance: Account, validated_data: dict):
        try:
            instance.platform_id = validated_data["platform"]
            instance.broker_id = validated_data["broker"]
            instance.name_en = validated_data["name_en"]
            instance.name_fa = validated_data["name_fa"]
            instance.published_at = validated_data["published_at"]
            instance.save()
            return instance
        except Exception as e:
            raise CustomExceptionOnlyMsg(str(e), status.HTTP_400_BAD_REQUEST)

    def create(self, validated_data: dict):
        try:
            instance = Account()
            instance.platform_id = validated_data["platform"]
            instance.broker_id = validated_data["broker"]
            instance.name_en = validated_data["name_en"]
            instance.name_fa = validated_data["name_fa"]
            instance.published_at = validated_data["published_at"]
            instance.save()
            return instance
        except Exception as e:
            print(e)
            raise CustomExceptionOnlyMsg(str(e), status.HTTP_400_BAD_REQUEST)

    def validate_platform(self, value):
        if not Platform.objects.filter(deleted_at=None, id=value).exists():
            raise CustomExceptionOnlyMsg("پلتفرم یافت نشد", status.HTTP_400_BAD_REQUEST)
        return value

    def validate(self, attrs: dict):
        if not Broker.objects.filter(id=attrs["broker"]).exists():
            raise CustomExceptionOnlyMsg("بروکر یافت نشد", status.HTTP_400_BAD_REQUEST)

        queryset = Account.objects.filter(name_en__iexact=attrs["name_en"], broker_id=attrs["broker"])
        if self.instance is not None:
            queryset = queryset.exclude(id=self.instance.id)
        if queryset.exists():
            raise CustomExceptionOnlyMsg("از قبل حسابی با این نام وجود دارد", status.HTTP_400_BAD_REQUEST)
        return attrs
