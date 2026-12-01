from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="owner_dashboard"),
    path(
    "toggle-online-ordering/",
    views.toggle_online_ordering,
    name="toggle_online_ordering"),
]