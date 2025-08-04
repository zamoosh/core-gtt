from .imports import *


@extend_schema(
    tags=["Symbol Admin"],
    description="<h2>All symbols, not depending to client</h2>",
    request=WriteUpdateSymbolSerializerAdmin,
    responses=ReadListSymbolSerializerAdmin,
)
@extend_schema_view(
    list=extend_schema(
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
    tick=extend_schema(
        filters=False,
        responses=paginated_time_response_serializer(ReadTickSymbolSerializerAdmin),
        description="get ticks of a specific symbol",
        parameters=[
            OpenApiParameter(
                name="page",
                type=OpenApiTypes.INT,
                location=OpenApiParameter.QUERY,
            ),
            OpenApiParameter(
                name="limit",
                type=OpenApiTypes.INT,
                location=OpenApiParameter.QUERY,
            ),
            OpenApiParameter(
                name="created_at__gte",
                type=OpenApiTypes.DATE,
                location=OpenApiParameter.QUERY,
            ),
            OpenApiParameter(
                name="created_at__lt",
                type=OpenApiTypes.DATETIME,
                location=OpenApiParameter.QUERY,
            ),
        ],
    ),
    # tick_time_based=extend_schema(
    #     filters=False,
    #     responses=paginated_response_serializer(ReadTickTimeBasedSymbolSerializerAdmin),
    #     parameters=[
    #         OpenApiParameter(
    #             name="page",
    #             type=OpenApiTypes.INT,
    #             location=OpenApiParameter.QUERY,
    #         ),
    #         OpenApiParameter(
    #             name="limit",
    #             type=OpenApiTypes.INT,
    #             location=OpenApiParameter.QUERY,
    #             description="in seconds",
    #             default=300,
    #             required=True,
    #         ),
    #         OpenApiParameter(
    #             name="created_at__gte",
    #             type=OpenApiTypes.DATE,
    #             location=OpenApiParameter.QUERY,
    #             default=datetime.datetime.now(tz=pytz.utc)
    #             - datetime.timedelta(seconds=WriteTickTimeBasedQuerySymbolSerializerAdmin.ALLOWED_TIME_PERIOD),
    #             required=True,
    #             allow_blank=False,
    #         ),
    #         OpenApiParameter(
    #             name="created_at__lt",
    #             type=OpenApiTypes.DATETIME,
    #             location=OpenApiParameter.QUERY,
    #             default=datetime.datetime.now(tz=pytz.utc),
    #             required=True,
    #         ),
    #     ],
    # ),
)
class SymbolApi(GenericViewSet, mixins.ListModelMixin, mixins.RetrieveModelMixin, mixins.UpdateModelMixin):
    lookup_field = "id"
    lookup_url_kwarg = "id"
    permission_classes = [IsAdminUser]
    serializer_class = WriteUpdateSymbolSerializerAdmin
    http_method_names = ["get", "head", "options", "trace", "patch", "put"]
    filter_backends = [CustomFilterBackend, CustomOrderingFilter, SearchFilter]
    filterset_class = SymbolFilter
    search_fields = ["name"]
    ordering_fields = [i[0] for i in SymbolFilter().filters["order_by"].field.choices]
    ordering = ["-id"]
    pagination_class = CustomPagination
    queryset = Symbol.objects.select_related(
        "client",
        "client__account",
        "client__account__broker",
        "standard_symbol",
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

    def get_queryset(self):
        queryset = super().get_queryset()
        match self.action:
            case "update" | "partial_update":
                queryset = Symbol.objects.filter(deleted_at=None)
            case "tick" | "tick_time_based":
                queryset = Symbol.objects.filter(deleted_at=None).only("id")
        return queryset

    def get_serializer_class(self):
        serializer_class = super().get_serializer_class()
        match self.action:
            case "list":
                serializer_class = ReadListSymbolSerializerAdmin
            case "retrieve":
                serializer_class = ReadRetrieveSymbolSerializerAdmin
            case "update" | "partial_update":
                serializer_class = WriteUpdateSymbolSerializerAdmin
            case "tick":
                serializer_class = ReadTickSymbolSerializerAdmin
            case "tick_time_based":
                serializer_class = ReadTickTimeBasedSymbolSerializerAdmin
        return serializer_class

    @action(methods=["get"], detail=True, pagination_class=CustomPagination)
    def tick(self, request, *args, **kwargs):
        instance = self.get_object()

        query_serializer = WriteTickQuerySymbolSerializerAdmin(data=request.query_params)
        query_serializer.is_valid(raise_exception=True)
        logger.info(query_serializer.get_time_period())
        # logger.info(query_serializer.validated_data)

        pipeline = [
            {
                "$match": {
                    "id": instance.id,
                }
            },
        ]

        if query_serializer.validated_data.get("created_at__gte") is not None:
            pipeline.append(
                {
                    "$match": {"created_at": {"$gte": query_serializer.validated_data["created_at__gte"]}},
                }
            )
        if query_serializer.validated_data.get("created_at__lt") is not None:
            pipeline.append(
                {
                    "$match": {"created_at": {"$lt": query_serializer.validated_data["created_at__lt"]}},
                }
            )

        # !== COUNT ==! #
        count_pipeline: list = copy.deepcopy(pipeline)
        count_pipeline.append(
            {
                "$count": "count",
            }
        )
        count = list(get_mongo()[Datapool.DB_NAME][Datapool.TICK].aggregate(count_pipeline))
        if len(count) == 0:
            count = 0
        else:
            count = count[0]["count"]
        # !== COUNT ==! #

        page = int(request.GET.get("page", 1))
        limit = int(request.GET.get("limit", 500))
        limit = 500 if limit > 500 else limit
        skip = (page - 1) * limit
        pipeline.append({"$sort": {"created_at": -1}})
        pipeline.append({"$skip": skip})
        pipeline.append({"$limit": limit})

        data = list(get_mongo()[Datapool.DB_NAME][Datapool.TICK].aggregate(pipeline))
        return ALPMongoTimeBases(
            request,
            self.get_serializer(data, many=True).data,
            count,
            query_serializer.validated_data,
        ).ret()

    # @action(methods=["get"], detail=True, pagination_class=CustomPagination, url_path="tick-time-based")
    # def tick_time_based(self, request, *args, **kwargs):
    #     instance = self.get_object()
    #
    #     query_serializer = WriteTickTimeBasedQuerySymbolSerializerAdmin(data=request.query_params)
    #     query_serializer.is_valid(raise_exception=True)
    #     period = query_serializer.get_time_period()
    #
    #     start: Optional[datetime.datetime] = None
    #     end: Optional[datetime.datetime] = None
    #     time_pipeline = [
    #         {
    #             "$match": {
    #                 "id": instance.id,
    #             },
    #         },
    #         {
    #             "$sort": {
    #                 "created_at": 1,
    #             }
    #         },
    #         {
    #             "$project": {
    #                 "_id": None,
    #                 "created_at": 1,
    #             }
    #         },
    #         {"$limit": 1},
    #         {
    #             "$unionWith": {
    #                 "coll": "new_tick",
    #                 "pipeline": [
    #                     {"$match": {"id": instance.id}},
    #                     {
    #                         "$group": {"_id": None, "created_at": {"$max": "$created_at"}},
    #                     },
    #                 ],
    #             }
    #         },
    #         {
    #             "$project": {
    #                 "_id": 0,
    #                 "created_at": 1,
    #             }
    #         },
    #     ]
    #
    #     # FIXME: change NEW_TICK to TICK
    #     res: list[MongoTick] = list(get_mongo()[Datapool.DB_NAME][Datapool.NEW_TICK].aggregate(time_pipeline))
    #     if len(res) == 2:
    #         start = res[0]["created_at"]
    #         end = res[1]["created_at"]
    #
    #     delta = math.fabs((end - start).total_seconds())
    #
    #     return Response(
    #         f"delta: {delta} - timeperiod: {period} - {delta//period}",
    #         status.HTTP_200_OK,
    #     )
    #     return ALPMongo(
    #         request,
    #         self.get_serializer(data, many=True).data,
    #         count,
    #     ).ret()
