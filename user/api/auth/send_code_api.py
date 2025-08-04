from .imports import *


@extend_schema(
    tags=SWAGGER_TAGS + ["Send Code"],
    request=WriteSendCodeSerializer,
    parameters=[
        OpenApiParameter(
            name="verify_type",
            description="Determines how you want to get the verification code",
            required=False,
            type=OpenApiTypes.INT,
            examples=[
                # OpenApiExample(
                #     name="email",
                #     summary="email",
                #     description="send your verification code in your email",
                #     value=1,
                # ),
                OpenApiExample(
                    name="sms",
                    summary="sms",
                    description="send your verification code in your phone number",
                    value=0,
                ),
            ],
            location=OpenApiParameter.QUERY,
        )
    ],
    responses={
        status.HTTP_200_OK: OpenApiResponse(
            response={
                "properties": {"msg": {"type": "string"}},
            },
            description="send code was successful",
        ),
        status.HTTP_400_BAD_REQUEST: OpenApiResponse(
            response={
                "properties": {"msg": {"type": "string"}},
            },
            description="Bad request",
        ),
    },
)
class SendCode(GenericAPIView):
    permission_classes = [AllowAny]
    serializer_class = WriteSendCodeSerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        if not serializer.is_valid():
            raise CustomExceptionOnlyMsg(
                "دیتای ارسالی معتبر نیست",
                status.HTTP_400_BAD_REQUEST,
            )

        username = serializer.validated_data["username"]
        user: User = User.objects.filter(cellphone=username, username=username, deleted_at=None).first()
        if user is None:
            user = User()
            user.cellphone = serializer.validated_data["username"]
            user.username = serializer.validated_data["username"]
            user.save()

        validate_serializer = WriteValidateSendCodeSerializer(data=request.GET, context=self.get_serializer_context())
        validate_serializer.is_valid(raise_exception=True)

        err, code = RedisAuth.save_verification_code(user, validate_serializer.validated_data["verify_type"],)
        if err is True:
            raise CustomExceptionOnlyMsg(code, status_code=status.HTTP_400_BAD_REQUEST)

        RedisAuth.send_otp(user, code, validate_serializer.validated_data["verify_type"])
        data = ReadSendCodeSerializer(user).data
        data.update({"msg": "کد با موفقیت ارسال شد"})
        return Response(data, status=status.HTTP_200_OK)
