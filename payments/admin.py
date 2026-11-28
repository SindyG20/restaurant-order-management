from django.contrib import admin
from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):

    list_display = (
        "order",
        "payment_method",
        "payment_status",
        "amount",
        "transaction_reference",
        "created_at"
    )

    search_fields = (
        "order__order_number",
        "transaction_reference"
    )

    list_filter = (
        "payment_method",
        "payment_status",
        "created_at"
    )