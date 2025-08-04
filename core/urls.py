# from django.conf import settings
from django.urls import path, include


from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
)
from library.drf_spectacular.custom_swagger_ui import CustomSwaggerView

urlpatterns = [
    path("", include("user.urls")),
    # path("", include("Node.urls")),
    # path("", include("edge.urls")),
]
urlpatterns += [
    path("api/schema/", SpectacularAPIView.as_view(api_version="1"), name="schema"),
    path("api/docs/", CustomSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path("api/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),
]

# === LATER WHEN STAGING ADDED, I'LL UNCOMMENT THEM === #
# if settings.DEBUG:
#     urlpatterns += [
#         path("api/schema/", SpectacularAPIView.as_view(api_version="1"), name="schema"),
#         path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
#         path("api/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),
#     ]
