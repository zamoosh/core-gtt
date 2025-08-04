from .imports import *


@extend_schema(
    tags=["Me"],
    request=ReadMeSerializer,
    filters=False,
    responses={
        status.HTTP_200_OK: ReadMeSerializer(many=False),
        status.HTTP_400_BAD_REQUEST: OpenApiResponse(
            response={
                "properties": {"msg": {"type": "string"}},
            },
            description="Bad request",
        ),
    },
)
class MeApi(GenericViewSet, mixins.ListModelMixin):
    permission_classes = [IsAuthenticated]
    serializer_class = ReadMeSerializer
    http_method_names = ["get"]
    pagination_class = None
    filter_backends = []
    queryset = User.objects.filter(is_active=True, deleted_at=None)

    def list(self, request, *args, **kwargs):
        serializer = self.get_serializer(request.user)
        return Response(serializer.data, status=status.HTTP_200_OK)
