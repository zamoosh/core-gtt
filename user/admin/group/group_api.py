from .imports import *


@extend_schema(
    tags=["Group Admin"],
    request=ReadGroupSerializer,
    responses={
        status.HTTP_200_OK: ReadGroupSerializer,
    },
    description="Retrieve the current user's data. Only `authenticated` users can perform this API.",
)
@extend_schema_view(
    add_perms=extend_schema(
        request=WriteGroupSerializer,
        responses={
            status.HTTP_200_OK: OpenApiResponse(
                response={
                    "properties": {"msg": {"type": "string"}},
                },
                description="Update profile was successful",
            ),
            status.HTTP_400_BAD_REQUEST: OpenApiResponse(
                response={
                    "properties": {"msg": {"type": "string"}},
                },
                description="Update profile was not successful",
            ),
        },
        description="Update the current user's profile. Only `authenticated` users can perform this API.",
    ),
)
class GroupApi(ModelViewSet):
    lookup_field = "id"
    lookup_url_kwarg = "id"
    http_method_names = ["get", "put", "post", "patch", "delete"]
    permission_classes = [IsAdminUser]
    serializer_class = WriteGroupSerializer
    read_serializer_class = ReadGroupSerializer
    write_permission_serializer_class = WriteGroupPermissionSerializer
    filter_backends = [DjangoFilterBackend, CustomOrderingFilter, SearchFilter]
    filterset_fields = {
        "name": ["icontains", "exact"],
        "id": ["exact"],
    }
    search_fields = ["name"]
    ordering_fields = ["id", "name"]
    ordering = ["-id"]
    pagination_class = CustomPagination
    queryset = Group.objects.all()
    swagger_tags = ["Group"]

    def get_object(self, prefetch: bool = False):
        # Perform the lookup filtering.
        lookup_url_kwarg = self.lookup_url_kwarg or self.lookup_field
        assert lookup_url_kwarg in self.kwargs, (
            "Expected view %s to be called with a URL keyword argument "
            'named "%s". Fix your URL conf, or set the `.lookup_field` '
            "attribute on the view correctly." % (self.__class__.__name__, lookup_url_kwarg)
        )

        filter_kwargs = {self.lookup_field: self.kwargs[lookup_url_kwarg]}
        if prefetch:
            obj: Group = self.queryset.prefetch_related("permissions").filter(**filter_kwargs).first()
        else:
            obj: Group = self.queryset.filter(**filter_kwargs).first()
        if obj is None:
            raise CustomException("یافت نشد", "msg", 404)
        return obj

    def get_serializer_class(self):
        if self.action in ["list", "retrieve"]:
            return self.read_serializer_class
        return super(GroupApi, self).get_serializer_class()

    @action(methods=["get"], detail=True, url_path="list-perms")
    def list_perms(self, request, *args, **kwargs):
        group = self.get_object(prefetch=True)
        queryset = group.permissions.all()

        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = ReadPermissionSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = ReadPermissionSerializer(queryset, many=True)
        return Response(serializer.data)

    @action(methods=["put"], detail=True, url_path="add-perms")
    def add_perms(self, request: Request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        instance = self.get_object(prefetch=True)
        serializer = self.write_permission_serializer_class(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)

        if getattr(instance, "_prefetched_objects_cache", None):
            # If 'prefetch_related' has been applied to a queryset, we need to
            # forcibly invalidate the prefetch cache on the instance.
            instance._prefetched_objects_cache = {}

        return Response(serializer.data)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)

        # === get instance and assign groups is had === #
        instance: Group = serializer.instance
        partial = kwargs.pop("partial", False)
        serializer = self.write_permission_serializer_class(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)

        return Response({"msg": "گروه با موفقیت ساخته شد"})

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        instance: Group = self.get_object(prefetch=True)

        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        if getattr(instance, "_prefetched_objects_cache", None):
            instance._prefetched_objects_cache = {}

        serializer = self.write_permission_serializer_class(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        if getattr(instance, "_prefetched_objects_cache", None):
            instance._prefetched_objects_cache = {}

        return Response({"msg": "با موفقیت انجام شده"})

    def destroy(self, request, *args, **kwargs):
        instance: Group = self.get_object(prefetch=True)
        instance.permissions.clear()
        self.perform_destroy(instance)
        update_sequence_by_model("auth", "group")
        update_sequence_by_table("auth_group_permissions", "id")
        return Response(status=status.HTTP_204_NO_CONTENT)
