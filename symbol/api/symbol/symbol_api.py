from .imports import *


@extend_schema(
    tags=["Symbol (for safe broker)"],
    description="<h2>All symbols, not depending to client</h2>",
)
@extend_schema_view(
    list=extend_schema(
        responses=ReadListSymbolSerializer,
        parameters=[
            OpenApiParameter(
                name="order_by",
                type=OpenApiTypes.STR,
                location=OpenApiParameter.QUERY,
                examples=[
                    OpenApiExample(
                        name=i[1],
                        value=i[0],
                    )
                    for i in SymbolFilter().filters["order_by"].field.choices
                ],
            ),
        ],
    ),
)
class SymbolApi(GenericViewSet, mixins.ListModelMixin):
    lookup_field = "id"
    lookup_url_kwarg = "id"
    permission_classes = [AllowAny]
    serializer_class = ReadListSymbolSerializer
    http_method_names = ["get", "head", "options", "trace"]
    filter_backends = [CustomFilterBackend, CustomOrderingFilter, SearchFilter]
    filterset_class = SymbolFilter
    search_fields = []
    ordering_fields = [i[0] for i in SymbolFilter().filters["order_by"].field.choices]
    ordering = ["-id"]
    pagination_class = CustomPagination
    queryset = Symbol.objects.select_related(
        "standard_symbol",
        "client",
        "client__account",
        "client__account__broker",
    ).filter(deleted_at=None)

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
