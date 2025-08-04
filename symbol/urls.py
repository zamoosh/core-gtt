from django.urls import path, include

app_name = 'symbol'


urlpatterns = [
    path(f"api/admin/{app_name}/", include("symbol.admin.urls")),
    path(f"api/{app_name}/", include("symbol.api.urls")),
]
