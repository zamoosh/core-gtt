from rest_framework.routers import DefaultRouter
from rest_framework_nested.routers import NestedDefaultRouter
from client.api.urls import router as client_router
from . import *

router = DefaultRouter()
router.register("standard-symbol", StandardSymbolApi)
router.register("symbol", SymbolApi)

symbol_router = NestedDefaultRouter(client_router, "c", lookup="client")
symbol_router.register("symbol", ClientSymbolApi)
urlpatterns = router.urls
urlpatterns += symbol_router.urls
