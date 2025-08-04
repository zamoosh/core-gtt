from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import *

permission_router = DefaultRouter()
permission_router.register("", PermissionApi)

urlpatterns = [path("", include(permission_router.urls))]
