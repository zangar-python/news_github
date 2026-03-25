from django.urls import path
from . import views

urlpatterns = [
    path("",views.main),
    path("msg/",views.message),
    path("quantities/",views.quantities),
    path("block/quantity/",views.set_quantity),
    path("block/quantity/<int:id>/delete/",views.delete_quantity)
]
