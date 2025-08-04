from .imports import *


@extend_schema(
    tags=["Permission Admin"],
)
class PermissionApi(ReadOnlyModelViewSet):
    lookup_field = "id"
    lookup_url_kwarg = "id"
    http_method_names = ["get"]
    permission_classes = [IsAdminUser]
    serializer_class = ReadPermissionSerializer
    filter_backends = [DjangoFilterBackend, CustomOrderingFilter, SearchFilter]
    filterset_fields = {
        "name": ["icontains", "exact"],
        "id": ["exact"],
    }
    search_fields = ["name"]
    ordering_fields = ["id", "name"]
    ordering = ["-id"]
    pagination_class = CustomPagination
    queryset = Permission.objects.all()
    swagger_tags = ["Permission"]

    def get_object(self):
        # Perform the lookup filtering.
        lookup_url_kwarg = self.lookup_url_kwarg or self.lookup_field
        assert lookup_url_kwarg in self.kwargs, (
            "Expected view %s to be called with a URL keyword argument "
            'named "%s". Fix your URL conf, or set the `.lookup_field` '
            "attribute on the view correctly."
            % (self.__class__.__name__, lookup_url_kwarg)
        )

        filter_kwargs = {self.lookup_field: self.kwargs[lookup_url_kwarg]}
        obj: Permission = self.queryset.filter(**filter_kwargs).first()
        if obj is None:
            raise CustomException("یافت نشد", "msg", 404)
        return obj
