"""
You need to install these packages first: "drf-spectacular" and "djangorestframework"

The class "CustomSwaggerView" is used instead of "SwaggerView", but with your swagger assets.
I've set my custom DNS url in "settings.SPECTACULAR_ASSETS_URL", if you wish to change it, go on

Sample usage:
urlpatterns = [
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", CustomSwaggerView.as_view(url_name="schema"), name="swagger-ui"),  👈
    path("api/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),
]
"""

from django.conf import settings
from rest_framework.response import Response
from rest_framework import status
from drf_spectacular.views import (
    SpectacularSwaggerView,
)
from drf_spectacular.settings import spectacular_settings
from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiTypes

from typing import Dict, Any


if spectacular_settings.SERVE_INCLUDE_SCHEMA:
    SCHEMA_KWARGS: Dict[str, Any] = {"responses": {status.HTTP_200_OK: OpenApiTypes.OBJECT}}

    if settings.USE_I18N:
        SCHEMA_KWARGS["parameters"] = [
            OpenApiParameter("lang", str, OpenApiParameter.QUERY, enum=list(dict(settings.LANGUAGES).keys()))
        ]
else:
    SCHEMA_KWARGS = {"exclude": True}


# !== Custom CND for swagger ui assets ==! #
class CustomSwaggerView(SpectacularSwaggerView):
    swagger_ui_css = f"{settings.SPECTACULAR_ASSETS_URL}/swagger-ui.css"
    swagger_ui_bundle = f"{settings.SPECTACULAR_ASSETS_URL}/swagger-ui-bundle.js"
    swagger_ui_standalone_preset_js = f"{settings.SPECTACULAR_ASSETS_URL}/swagger-ui-standalone-preset.js"
    favicon = f"{settings.SPECTACULAR_ASSETS_URL}/favicon-32x32.png"

    @extend_schema(**SCHEMA_KWARGS)
    def get(self, request, *args, **kwargs):
        return Response(
            data={
                "title": self.title,
                "swagger_ui_css": self.swagger_ui_css,
                "swagger_ui_bundle": self.swagger_ui_bundle,
                "swagger_ui_standalone": self.swagger_ui_standalone_preset_js,
                "favicon_href": self.favicon,
                "schema_url": self._get_schema_url(request),
                "settings": self._dump(spectacular_settings.SWAGGER_UI_SETTINGS),
                "oauth2_config": self._dump(spectacular_settings.SWAGGER_UI_OAUTH2_CONFIG),
                "template_name_js": self.template_name_js,
                "script_url": None,
                "csrf_header_name": self._get_csrf_header_name(),
                "schema_auth_names": self._dump(self._get_schema_auth_names()),
            },
            template_name=self.template_name,
            headers={
                "Cross-Origin-Opener-Policy": "unsafe-none",
            },
        )
