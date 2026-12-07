
from django.urls import path
from . import views

urlpatterns = [
    path(
        "initialize/<int:payment_id>/",
        views.initialize_paystack_payment,
        name="initialize_paystack_payment"
    ),
    path(
    "verify/",
    views.verify_paystack_payment,
    name="verify_paystack_payment"
    ),
    path(
    "webhook/",
    views.paystack_webhook,
    name="paystack_webhook"
    ),
    path(
    "retry/<int:payment_id>/",
    views.retry_paystack_payment,
    name="retry_paystack_payment"
),
]
