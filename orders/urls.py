from django.urls import path
from . import views

urlpatterns = [
    path("history/", views.order_history, name="order_history"),
    path("<int:order_id>/track/", views.order_tracking, name="order_tracking"),
]