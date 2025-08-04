from .imports import *
from .read import ReadUserSerializerAdmin


class WriteCreateUserSerializerAdmin(serializers.Serializer):
    username = serializers.CharField(trim_whitespace=True)
    first_name = serializers.CharField(trim_whitespace=True, allow_null=True)
    last_name = serializers.CharField(trim_whitespace=True, allow_null=True)
    # url = serializers.URLField(trim_whitespace=True)
    # platform = serializers.CharField(trim_whitespace=True)
    password = serializers.CharField(allow_blank=True, required=False)
    confirm_password = serializers.CharField(allow_blank=True, required=False)

    def to_representation(self, instance: User):
        match self.context["view"].action:
            case "create":
                ret = {"msg": "با موفقیت ساخته شد"}
            case "update":
                ret = {"msg": "با موفقیت بروز رسانی شد"}
            case _:
                ret = ReadUserSerializerAdmin(instance).data
        return ret

    def create(self, validated_data: dict):
        try:
            instance = User()
            instance.username = validated_data["username"]
            instance.cellphone = validated_data["username"]
            instance.first_name = validated_data.get("first_name")
            instance.last_name = validated_data.get("last_name")
            # instance.url = validated_data["url"]
            # instance.platform = validated_data["platform"].lower()
            if (
                validated_data.get("password")
                and validated_data["password"] == validated_data["confirm_password"]
                and len(validated_data["password"]) > 0
                and len(validated_data["confirm_password"]) > 0
            ):
                instance.set_password(validated_data["password"])
            instance.save()
            return instance
        except Exception as e:
            raise CustomExceptionOnlyMsg(str(e), status.HTTP_424_FAILED_DEPENDENCY)

    def update(self, instance: User, validated_data: dict):
        try:
            instance.first_name = validated_data.get("first_name")
            instance.last_name = validated_data.get("last_name")
            # instance.url = validated_data["url"]
            # instance.platform = validated_data["platform"].lower()
            if (
                validated_data.get("password")
                and validated_data["password"] == validated_data["confirm_password"]
                and len(validated_data["password"]) > 0
                and len(validated_data["confirm_password"]) > 0
            ):
                instance.set_password(validated_data["password"])
            instance.save(update_fields=["password", "updated_at", "first_name", "last_name", "url", "platform", "type"])
            return instance
        except Exception as e:
            raise CustomExceptionOnlyMsg(str(e), status.HTTP_424_FAILED_DEPENDENCY)

    def validate_username(self, value):
        queryset = User.objects.filter(Q(deleted_at=None) & (Q(username=value) | Q(cellphone=value)))
        if self.instance is not None:
            queryset = queryset.exclude(id=self.instance.id)
        if queryset.exists():
            raise CustomExceptionOnlyMsg("کاربری با این نام کاربری از قبل وجود دارد", status.HTTP_400_BAD_REQUEST)
        return value
