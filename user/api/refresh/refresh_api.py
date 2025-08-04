from .imports import *


@extend_schema(
    tags=["Refresh"],
    request=WriteRefreshSerializer,
    filters=False,
    responses={
        status.HTTP_200_OK: ReadVerifySerializer,
        status.HTTP_400_BAD_REQUEST: OpenApiResponse(
            response={
                "properties": {"msg": {"type": "string"}},
            },
            description="Bad request",
        ),
    },
)
class RefreshApi(GenericViewSet, mixins.CreateModelMixin):
    permission_classes = [AllowAny]
    serializer_class = WriteRefreshSerializer
    http_method_names = ["post"]
    queryset = None

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_200_OK, headers=headers)
