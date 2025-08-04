from .imports import *


@extend_schema(
    tags=["User Admin"],
    responses=ReadUserSerializerAdmin,
    request=WriteCreateUserSerializerAdmin,
)
@extend_schema_view(
    update=extend_schema(
        description="<h1>username wont be updated</h1>",
    ),
    partial_update=extend_schema(
        description="<h1>username wont be updated</h1>",
    ),
    destroy=extend_schema(
        description="<h2>Note that deleting a user, will delete all it's token too.</h2>",
    ),
    types=extend_schema(
        examples=[
            OpenApiExample(
                name="example 1",
                value=[{"name": v, "value": v} for v in UserType.values],
            )
        ],
        responses=ReadUserTypeSerializerAdmin,
    ),
)
class UserApi(ModelViewSet):
    permission_classes = [IsAdminUser]
    lookup_field = "id"
    lookup_url_kwarg = "id"
    serializer_class = WriteCreateUserSerializerAdmin
    filter_backends = [CustomFilterBackend, CustomOrderingFilter, SearchFilter]
    filterset_class = UserFilter
    search_fields = ["cellphone", "username"]
    ordering_fields = ["cellphone", "username", "type", "is_superuser", "is_staff"]
    ordering = ["-id"]
    pagination_class = CustomPaginationUser
    queryset = User.objects.filter(deleted_at=None).annotate(
        full_name=Concat(F("first_name"), Value(" "), F("last_name"))
    )

    def get_queryset(self):
        queryset = super().get_queryset()
        match self.action:
            case "forex":
                queryset = User.objects.filter(deleted_at=None, type=UserType.FOREX)

        return queryset

    def get_object(self) -> User:
        # Perform the lookup filtering.
        lookup_url_kwarg = self.lookup_url_kwarg or self.lookup_field
        assert lookup_url_kwarg in self.kwargs, (
            "Expected view %s to be called with a URL keyword argument "
            'named "%s". Fix your URL conf, or set the `.lookup_field` '
            "attribute on the view correctly." % (self.__class__.__name__, lookup_url_kwarg)
        )

        filter_kwargs = {self.lookup_field: self.kwargs[lookup_url_kwarg]}
        obj = self.get_queryset().filter(**filter_kwargs).first()
        if obj is None:
            if self.action == "destroy":
                raise CustomExceptionOnlyMsg(None, status.HTTP_204_NO_CONTENT)
            raise CustomExceptionOnlyMsg("یافت نشد", status.HTTP_404_NOT_FOUND)
        return obj

    def get_serializer_class(self):
        serializer = super(UserApi, self).get_serializer_class()
        match self.action:
            case "list" | "retrieve":
                serializer = ReadUserSerializerAdmin
            case "types":
                serializer = ReadUserTypeSerializerAdmin
            case "forex":
                serializer = ReadForexUserSerializerAdmin
        return serializer

    @action(methods=["get"], detail=False)
    def types(self, request, *args, **kwargs):
        self.filter_backends = None
        self.search_fields = None
        self.pagination_class = None
        self.filterset_fields = None
        return Response(
            ReadUserTypeSerializerAdmin([{"name": v, "value": v} for v in UserType.values], many=True).data,
            status.HTTP_200_OK,
        )
