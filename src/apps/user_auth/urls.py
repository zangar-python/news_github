from django.urls import path , include
from . import views

blocks = [
    path("login/",views.login_block),
    path("register/",views.register_block)
]

urlpatterns = [
    path("login/",views.login),
    path("register/",views.register),
    path("logout/",views.logout),
    path("block/",include(blocks))
]
