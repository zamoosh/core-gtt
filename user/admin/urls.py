from rest_framework.routers import DefaultRouter
from . import *

router = DefaultRouter()
router.register("permission", PermissionApi)
router.register("group", GroupApi)
router.register("report", ReportApi, basename="report")
router.register("", UserApi)

urlpatterns = router.urls
