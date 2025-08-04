from django.urls import path
from . import *

urlpatterns = [
    path("list/", SessionList.as_view()),
    path("<str:_id>/", Session.as_view()),
]
