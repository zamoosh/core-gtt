from django.urls import path, include

app_name = "broker"

urlpatterns = [
    path(f"api/admin/{app_name}/", include("broker.admin.urls")),
]
