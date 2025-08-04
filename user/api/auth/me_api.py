from .imports import *


@extend_schema(
    tags=SWAGGER_TAGS + ["Me"],
    request=WriteMeSerializer,
    responses={
        status.HTTP_200_OK: ReadMeSerializer,
    },
    description="Retrieve the current user's data. Only `authenticated` users can perform this API.",
)
class MeApi(RetrieveAPIView, UpdateAPIView):
    lookup_field = "id"
    permission_classes = [IsAuthenticated]
    http_method_names = ["get", "patch"]
    serializer_class = WriteMeSerializer
    queryset = User.objects.filter(deleted_at=None).annotate(
        full_name=Concat(F("first_name"), Value(" "), F("last_name"), output_field=CharField())
    )

    def get_object(self) -> User:
        obj = self.get_queryset().filter(id=self.request.user.id).first()
        if obj is None:
            raise CustomExceptionOnlyMsg("یافت نشد", status.HTTP_404_NOT_FOUND)
        return obj

    def get_serializer_class(self):
        serializer_class = super().get_serializer_class()
        match self.request.method.lower():
            case "get":
                serializer_class = ReadMeSerializer
        return serializer_class

    def partial_update(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = WriteMeSerializer(
            data=request.data,
            instance=instance,
            context=self.get_serializer_context(),
            partial=True,
        )
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(serializer.data, status.HTTP_200_OK)
