from .imports import *


@extend_schema(
    tags=["Logout"],
    request=None,
    responses={
        status.HTTP_200_OK: OpenApiResponse(
            response={
                "properties": {"msg": {"type": "string"}},
            },
        ),
    },
)
class LogoutApi(GenericViewSet, mixins.CreateModelMixin):
    permission_classes = [AllowAny]
    http_method_names = ["post"]
    serializer_class = ReadLogoutSerializer


    def create(self, request, *args, **kwargs):
        return Response(ReadLogoutSerializer({"msg": "شما با موفقیت خارج شدید"}).data, status=status.HTTP_200_OK)
