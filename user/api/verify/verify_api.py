from .imports import *


@extend_schema(
    tags=["Verify"],
    description="<h1>Data needed for login</h1> <br /> <h2>Note that only one of `password` or `code` is required!</h2>",
    request=WriteVerifySerializer,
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
class VerifyApi(GenericViewSet, mixins.CreateModelMixin):
    permission_classes = [AllowAny]
    serializer_class = WriteVerifySerializer
    http_method_names = ["post"]
    queryset = User.objects.filter(is_active=True, deleted_at=None)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_200_OK, headers=headers)
