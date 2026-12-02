from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="owner_dashboard"),
    path(
    "toggle-online-ordering/",
    views.toggle_online_ordering,
    name="toggle_online_ordering"),
    path("menu/", views.manage_menu, name="manage_menu"),
    path("menu/add/", views.add_menu_item, name="add_menu_item"),
    path("menu/<int:item_id>/edit/", views.edit_menu_item, name="edit_menu_item"),
    path("staff/add/", views.add_staff, name="add_staff"),
    path("staff/manage/", views.manage_staff, name="manage_staff"),
    path(
    "staff/<int:staff_id>/toggle-status/",
    views.toggle_staff_status,
    name="toggle_staff_status"
),
]