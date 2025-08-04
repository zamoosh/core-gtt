from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import *

group_router = DefaultRouter()
group_router.register("", GroupApi)

urlpatterns = [path("", include(group_router.urls))]
