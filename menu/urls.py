
from django.urls import path
from . import views

urlpatterns = [
    path("", views.menu_list, name="menu_list"),

    path(
        "staff-management/",
        views.staff_menu_management,
        name="staff_menu_management"
    ),

    path(
        "staff-management/<int:item_id>/toggle-availability/",
        views.toggle_menu_item_availability,
        name="toggle_menu_item_availability"
    ),
]
