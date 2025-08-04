from .imports import *


class WriteVerifySerializer(serializers.Serializer):
    username = serializers.CharField(max_length=25, trim_whitespace=True, help_text="user username")
    password = serializers.CharField(trim_whitespace=True, allow_null=True, required=False, help_text="user password")
    code = serializers.CharField(allow_null=True, required=False)

    def validate(self, attrs: dict):
        if attrs.get("password") is None and attrs.get("code") is None:
            raise CustomExceptionOnlyMsg(
                "یا کد یا رمز عبور باید وارد شوند",
                status_code=status.HTTP_400_BAD_REQUEST,
            )

        return attrs

    def validate_username(self, value: str):
        if len(value) != 11:
            raise CustomExceptionOnlyMsg(
                "طول شماره موبایل باید ۱۱ کاراکتر باشد",
                status_code=status.HTTP_400_BAD_REQUEST,
            )
        if value.isdigit() is False:
            raise CustomExceptionOnlyMsg(
                "شماره موبایل باید کاملا عددی باشد",
                status_code=status.HTTP_400_BAD_REQUEST,
            )

        return value
