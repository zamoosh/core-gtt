from .imports import *


@extend_schema_serializer(
    many=False,
    examples=[
        OpenApiExample(
            name="example 1",
            description="For now, OTP login/signup is possible via SMS only.",
            value={
                "username": "09123456789",
            },
        )
    ],
)
class WriteSendCodeSerializer(serializers.Serializer):
    username = serializers.CharField(trim_whitespace=True)

    def validate_username(self, value):
        if len(value) != 11:
            raise CustomExceptionOnlyMsg("نام کاربری باید ۱۱ کاراکتر باشد", status.HTTP_400_BAD_REQUEST)

        if not value.isdigit():
            raise CustomExceptionOnlyMsg("نام کاربری باید عددی باشد", status.HTTP_400_BAD_REQUEST)

        return value


class WriteValidateSendCodeSerializer(serializers.Serializer):
    verify_type = serializers.ChoiceField(choices=[SMS_VERIFICATION])

    def validate_verify_type(self, value):
        try:
            return int(value)
        except ValueError:
            raise CustomExceptionOnlyMsg("پارامتر لاگین باید عددی باشد", status.HTTP_400_BAD_REQUEST)
