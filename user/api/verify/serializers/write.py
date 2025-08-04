from .imports import *
from .read import ReadVerifySerializer


@extend_schema_serializer(
    examples=[
        OpenApiExample(
            name="login via password",
            value={
                "username": "09123456789",
                "password": "<PASSWORD>",
            },
        ),
        OpenApiExample(
            name="login via code",
            value={
                "username": "09123456789",
                "code": "<CODE>",
            },
        ),
    ],
)
class WriteVerifySerializer(serializers.Serializer):
    username = serializers.CharField(max_length=25, trim_whitespace=True)
    password = serializers.CharField(allow_null=True, required=False)
    code = serializers.CharField(allow_null=True, required=False)

    def to_representation(self, instance):
        return ReadVerifySerializer(instance).data

    def create(self, validated_data: dict) -> dict[str, str] | None:
        user = User.objects.filter(username=validated_data["username"], deleted_at=None).first()
        if user is None:
            raise CustomExceptionOnlyMsg("کاربر یافت نشد", status_code=status.HTTP_400_BAD_REQUEST)

        verify_status = False
        if validated_data["password"]:
            password = validated_data["password"]
            if password is None:
                raise CustomExceptionOnlyMsg(
                    "وارد کردن پسورد الزامی است",
                    status_code=status.HTTP_400_BAD_REQUEST,
                )

            logger.info(f"{validated_data['username']} {validated_data['password']}")
            user: User | None = authenticate(
                username=validated_data["username"], password=password, backend="ModelBackend"
            )

            if user is None:
                raise CustomExceptionOnlyMsg(
                    "کاربری با چنین نام کاربری و پسورد یافت نشد",
                    status_code=status.HTTP_400_BAD_REQUEST,
                )

            verify_status = True
        # elif validated_data.get("code"):
        #     code = validated_data["code"]
        #
        #     verify_type = request.GET.get("verify_type")
        #     if verify_type is None:
        #         raise CustomExceptionOnlyMsg("لطفا روش ارسال کد را مشخص کنید", status.HTTP_400_BAD_REQUEST)
        #     try:
        #         verify_type = int(verify_type)
        #     except ValueError:
        #         raise CustomExceptionOnlyMsg("مقدار روش ارسال کد معتبر نیست", status.HTTP_400_BAD_REQUEST)
        #
        #     if not (verify_type in (SMS_VERIFICATION,)):
        #         raise CustomExceptionOnlyMsg("مقدار روش ارسال کد معتبر نیست", status.HTTP_400_BAD_REQUEST)
        #
        #     verify_status = RedisAuth.get_verification_code(user, code, verify_type)
        else:
            raise CustomExceptionOnlyMsg("پارامترهای ورودی اشتباه است", status_code=status.HTTP_400_BAD_REQUEST)

        if verify_status is True:
            refresh = RefreshToken.for_user(user)
            context = {
                "access": str(refresh.access_token),
                "refresh": str(refresh),
                "msg": "شما با موفقت وارد شدید",
            }

            user.last_login = datetime.datetime.now(tz=pytz.utc)
            user.save(update_fields=["last_login", "updated_at"])
            return context

    def validate(self, attrs: dict):
        if attrs.get("password") is None and attrs.get("code") is None:
            raise CustomExceptionOnlyMsg(
                "یا کد یا رمز عبور باید وارد شوند",
                status_code=status.HTTP_400_BAD_REQUEST,
            )

        return attrs
