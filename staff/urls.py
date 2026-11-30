from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="staff_dashboard"),
    path(
    "orders/<int:order_id>/update-status/",
    views.update_order_status,
    name="update_order_status"),
    path(
    "orders/<int:order_id>/mark-payment-received/",
    views.mark_payment_received,
    name="mark_payment_received"),
]