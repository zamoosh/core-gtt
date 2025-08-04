from rest_framework.routers import DefaultRouter
from . import *

router = DefaultRouter()
router.register("b", BrokerApi)
router.register("a", AccountApi)
router.register("platform", PlatformApi)

urlpatterns = router.urls
