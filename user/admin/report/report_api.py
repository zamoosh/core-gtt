from .imports import *


@extend_schema(
    tags=["User Report Admin"],
    responses={
        status.HTTP_200_OK: OpenApiResponse(
            response=ReadUserReportSerializerAdmin,
        ),
        status.HTTP_400_BAD_REQUEST: OpenApiResponse(
            response={
                "properties": {"msg": {"type": "string"}},
            },
            description="Bad request, may session did not found!",
        ),
    },
)
class ReportApi(GenericViewSet, mixins.ListModelMixin):
    http_method_names = ["get"]
    permission_classes = [IsAdminUser]
    serializer_class = ReadUserReportSerializerAdmin
    pagination_class = []
    queryset = User.objects.filter(deleted_at=None)

    async def get_data(self):
        last_week = datetime.datetime.now().replace(tzinfo=pytz.UTC) - datetime.timedelta(days=7)
        return {
            "users": {
                "name": "تعداد کاربرها",
                "count": await self.queryset.acount(),
                "icon": "fa-users",
                "router_link": "/user",
                "query_params": {},
                "color": "#5f8156",
            },
            "new_users": {
                "name": "کاربران جدید از هفته‌ی گذشته",
                "count": await self.queryset.filter(created_at__gte=last_week).acount(),
                "icon": "fa-users-medical",
                "color": "#4a6543",
            },
            "admin_users": {
                "name": "کاربران ادمین",
                "count": await self.queryset.filter(is_superuser=True, is_active=True).acount(),
                "icon": "fa-users-medical",
                "color": "#4a6543",
            },
        }

    def list(self, request, *args, **kwargs):
        data = async_to_sync(self.get_data)()
        return Response(ReadUserReportSerializerAdmin(data).data, status.HTTP_200_OK)
