from django.contrib import admin
from django.urls import path

from doacoes.views import home, projeto_home

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="home"),
    path("projeto/", projeto_home, name="projeto_home"),
]

