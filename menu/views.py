from django.shortcuts import render, redirect, get_object_or_404
from menu.models import MenuItem
from menu.forms import MenuItemForm

#Retrieves all available menu items from the database and renders them in the menu_list.html template through Django ORM.
def menu_list(request):
    menu_items = MenuItem.objects.filter(
        is_available=True
    ).order_by("item_type", "name")

    is_owner = (
        request.user.is_authenticated
        and request.user.groups.filter(name="Owner").exists()
    )

    return render(request, "menu/menu_list.html", {
        "menu_items": menu_items,
        "is_owner": is_owner
    })