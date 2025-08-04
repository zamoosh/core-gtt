from .imports import *


@extend_schema(
    tags=["Account Admin"],
    request=WriteAccountSerializerAdmin,
    responses=ReadAccountSerializerAdmin,
)
@extend_schema_view(
    list=extend_schema(
        parameters=[
            OpenApiParameter(
                name="order_by",
                required=False,
                style="form",
                location=OpenApiParameter.QUERY,
                type=OpenApiTypes.STR,
                examples=[
                    OpenApiExample(
                        name=i[1],
                        value=i[0],
                    )
                    for i in AccountFilter().filters["order_by"].field.choices
                ],
            ),
        ],
    ),
)
class AccountApi(ModelViewSet):
    lookup_field = "id"
    lookup_url_kwarg = "id"
    permission_classes = [IsAdminUser]
    serializer_class = WriteAccountSerializerAdmin
    filter_backends = [CustomFilterBackend, CustomOrderingFilter, SearchFilter]
    filterset_class = AccountFilter
    search_fields = ["name_en", "name_en", "name_fa"]
    ordering = ["-created_at"]
    pagination_class = CustomPagination
    queryset = Account.objects.select_related("broker").filter(deleted_at=None)

    def get_object(self) -> Account:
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

    def get_serializer_class(self):
        serializer_class = super().get_serializer_class()
        match self.action:
            case "retrieve" | "list":
                serializer_class = ReadAccountSerializerAdmin
        return serializer_class

    def destroy(self, request, *args, **kwargs):
        raise CustomExceptionOnlyMsg("فعلا در دسترس نیست", status.HTTP_400_BAD_REQUEST)
