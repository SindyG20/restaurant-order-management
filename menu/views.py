from django.shortcuts import render
from .models import MenuItem

#Retrieves all available menu items from the database and renders them in the menu_list.html template through Django ORM.
def menu_list(request):
    menu_items = MenuItem.objects.filter(
        is_available=True
    ).order_by("item_type", "name")
    
    

    return render(request, "menu/menu_list.html", {
        "menu_items": menu_items
    })