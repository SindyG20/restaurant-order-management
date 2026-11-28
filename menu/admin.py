from django.contrib import admin
from .models import MenuItem

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "item_type",
        "price",
        "is_available"
    )

    search_fields = (
        "name",
    )

    list_filter = (
        "item_type",
        "is_available"
    )