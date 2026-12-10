from django.shortcuts import render, redirect, get_object_or_404
from menu.models import MenuItem
from menu.forms import MenuItemForm
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.views.decorators.http import require_POST

#Retrieves all available menu items from the database and renders them in the menu_list.html template through Django ORM.
def menu_list(request):
    menu_items = MenuItem.objects.filter(
        is_available=True
    ).order_by("item_type", "name")

    is_owner = (
        request.user.is_authenticated
        and request.user.groups.filter(name="Owner").exists()
    )
    
    is_online_staff = (
        request.user.is_authenticated
        and request.user.groups.filter(name="Online Staff").exists()
    )

    return render(request, "menu/menu_list.html", {
        "menu_items": menu_items,
        "is_owner": is_owner,
        "is_online_staff": is_online_staff,
    })
    

@login_required(login_url="login")
def staff_menu_management(request):

    is_online_staff = request.user.groups.filter(
        name="Online Staff"
    ).exists()

    if not is_online_staff:
        return HttpResponseForbidden(
            "You do not have permission to manage the menu."
        )

    menu_items = MenuItem.objects.all().order_by(
        "item_type", "name"
    )

    return render(
        request,
        "menu/staff_menu_management.html",
        {
            "menu_items": menu_items,
        }
    )


@login_required(login_url="login")
@require_POST
def toggle_menu_item_availability(request, item_id):

    is_online_staff = request.user.groups.filter(
        name="Online Staff"
    ).exists()

    if not is_online_staff:
        return HttpResponseForbidden(
            "You do not have permission to update menu availability."
        )

    item = get_object_or_404(MenuItem, id=item_id)

    item.is_available = not item.is_available
    item.save(update_fields=["is_available"])

    return redirect("staff_menu_management")
