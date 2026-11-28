from django.contrib import admin
from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):

    list_display = (
        "order_number",
        "customer",
        "order_status",
        "payment_status",
        "created_at"
    )

    search_fields = (
        "order_number",
        "customer__username"
    )

    list_filter = (
        "order_status",
        "payment_status",
        "created_at"
    )

    inlines = [OrderItemInline]