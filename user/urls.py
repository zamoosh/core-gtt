from django.urls import path, include

app_name = "user"

urlpatterns = [
    path(f"api/{app_name}/", include(f"user.api.urls")),
    path(f"api/admin/{app_name}/", include(f"user.admin.urls")),
]
