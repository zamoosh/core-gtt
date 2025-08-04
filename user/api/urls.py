from rest_framework.routers import DefaultRouter
from . import *

router = DefaultRouter()
router.register("verify", VerifyApi)
router.register("logout", LogoutApi, basename="logout")
router.register("me", MeApi, basename="me")
router.register("refresh", RefreshApi, basename="refresh")


urlpatterns = router.urls
