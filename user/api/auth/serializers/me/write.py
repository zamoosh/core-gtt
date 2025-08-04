from .imports import *
from . import ReadMeSerializer


class WriteMeSerializer(serializers.Serializer):
    first_name = serializers.CharField(trim_whitespace=True)
    last_name = serializers.CharField(trim_whitespace=True)
    email = serializers.EmailField(allow_null=True, required=False, trim_whitespace=True)
    birthdate = serializers.DateField(allow_null=True)
    gender = serializers.ChoiceField(choices=UserGender.choices)
    password = serializers.CharField(trim_whitespace=True, allow_null=True, allow_blank=True, required=False)
    confirm_password = serializers.CharField(trim_whitespace=True, allow_null=True, allow_blank=True, required=False)

    def to_representation(self, instance):
        ret = ReadMeSerializer(instance).data
        ret["msg"] = "پروفایل بروزرسانی شد"
        return ret

    def update(self, instance: User, validated_data: dict):
        try:
            instance.first_name = validated_data["first_name"]
            instance.last_name = validated_data["last_name"]
            instance.email_verified = False if instance.email != validated_data["email"] else True
            instance.email = validated_data["email"]
            instance.birthdate = validated_data["birthdate"]
            instance.gender = validated_data["gender"]

            if len(validated_data["password"]) > 0 and (
                validated_data.get("password") == validated_data.get("confirm_password")
            ):
                instance.set_password(validated_data["password"])

            instance.save(
                update_fields=[
                    "first_name",
                    "last_name",
                    "email",
                    "email_verified",
                    "birthdate",
                    "updated_at",
                    "gender",
                    "password",
                ],
            )
            return instance
        except Exception as e:
            raise CustomExceptionOnlyMsg(str(e), status.HTTP_424_FAILED_DEPENDENCY)
