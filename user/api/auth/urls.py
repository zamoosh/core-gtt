from django.urls import path
from . import *


urlpatterns = [
    # path("send-code/", SendCode.as_view()),
    path("verify/", Verify.as_view()),
    path("logout/", Logout.as_view()),
    path("me/", MeApi.as_view()),
]
