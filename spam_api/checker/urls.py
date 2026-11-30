from django.urls import path
from .views import check_email

urlpatterns = [
    path("check/", check_email),
]
