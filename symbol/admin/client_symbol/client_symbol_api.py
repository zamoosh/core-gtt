from .imports import *


@extend_schema(
    tags=["Client Symbol Admin"],
    description="Symbols of a Client",
    request=WriteUpdateClientSymbolSerializerAdmin,
    responses=ReadClientSymbolSerializerAdmin,
    parameters=[
        OpenApiParameter(
            name="client_id",
            location="path",
            type=OpenApiTypes.INT,
        ),
    ],
)
@extend_schema_view(
    create=extend_schema(
        description="Creates a `Symbol` for given `Client`",
        request=WriteCreateClientSymbolSerializerAdmin,
        responses=OpenApiResponse(
            response={
                "properties": {"msg": {"type": "string"}},
            },
        ),
    ),
    update=extend_schema(
        description="Sets the `StandardSymbol` for the given `Client` and underlining `Symbol`",
        request=WriteUpdateClientSymbolSerializerAdmin,
        responses=OpenApiResponse(
            response={
                "properties": {"msg": {"type": "string"}},
            },
        ),
    ),
)
class ClientSymbolApi(
    GenericViewSet, mixins.ListModelMixin, mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.CreateModelMixin
):
    lookup_field = "id"
    lookup_url_kwarg = "id"
    permission_classes = [IsAdminUser]
    serializer_class = WriteCreateClientSymbolSerializerAdmin
    http_method_names = ["get", "head", "options", "trace", "post", "patch"]
    filter_backends = [CustomFilterBackend, CustomOrderingFilter, SearchFilter]
    filterset_class = SymbolFilter
    search_fields = ["name"]
    ordering_fields = [i[0] for i in SymbolFilter().filters["order_by"].field.choices]
    ordering = ["-id"]
    pagination_class = CustomPagination
    queryset = Symbol.objects.select_related("client", "standard_symbol").filter(deleted_at=None)

    def initial(self, request, *args, **kwargs):
        if not Client.objects.filter(deleted_at=None, id=kwargs["client_id"]).exists():
            raise CustomExceptionOnlyMsg("کلاینت یافت نشد", status.HTTP_400_BAD_REQUEST)
        return super().initial(request, *args, **kwargs)

    def get_object(self) -> Symbol:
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
            raise CustomExceptionOnlyMsg("یافت نشد", status.HTTP_404_NOT_FOUND)
        return obj

    def get_queryset(self):
        queryset = super().get_queryset().filter(client_id=self.kwargs["client_id"])
        match self.action:
            case "update" | "partial_update":
                queryset = Symbol.objects.filter(deleted_at=None)
        return queryset

    def get_serializer_class(self):
        serializer_class = super().get_serializer_class()
        match self.action:
            case "retrieve" | "list":
                serializer_class = ReadClientSymbolSerializerAdmin
            case "create":
                serializer_class = WriteCreateClientSymbolSerializerAdmin
            case "update" | "partial_update":
                serializer_class = WriteUpdateClientSymbolSerializerAdmin
        return serializer_class
