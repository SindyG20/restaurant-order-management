from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.http import HttpResponseForbidden
from django.db.models import Sum

from .models import OnlineOrderingSetting
from orders.models import Order
from payments.models import Payment

from menu.models import MenuItem
from menu.forms import MenuItemForm

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from accounts.forms import CustomerRegistrationForm


@login_required(login_url="login")
def dashboard(request):

    has_access = request.user.groups.filter(
        name="Owner"
    ).exists()

    if not has_access:
        return HttpResponseForbidden(
            "You do not have permission to access this dashboard."
        )

    setting, created = OnlineOrderingSetting.objects.get_or_create(
        pk=1,
        defaults={"is_accepting_orders": True}
    )

    total_orders = Order.objects.count()

    paid_orders = Payment.objects.filter(
        payment_method=Payment.PaymentMethod.PAYSTACK,
        payment_status=Payment.PaymentStatus.SUCCESSFUL
    ).count()

    awaiting_payment = Order.objects.filter(
        payment_status__in=["pending", "unpaid"]
    ).count()

    preparing_orders = Order.objects.filter(
        order_status=Order.OrderStatus.PREPARING
    ).count()

    ready_orders = Order.objects.filter(
        order_status=Order.OrderStatus.READY
    ).count()

    online_revenue = Payment.objects.filter(
        payment_method=Payment.PaymentMethod.PAYSTACK,
        payment_status=Payment.PaymentStatus.SUCCESSFUL
    ).aggregate(
        total=Sum("amount")
    )["total"] or 0

    return render(request, "owner/dashboard.html", {
        "ordering_setting": setting,
        "total_orders": total_orders,
        "paid_orders": paid_orders,
        "awaiting_payment": awaiting_payment,
        "preparing_orders": preparing_orders,
        "ready_orders": ready_orders,
        "online_revenue": online_revenue
    })


@login_required(login_url="login")
@require_POST
def toggle_online_ordering(request):

    has_access = request.user.groups.filter(
        name__in=["Online Staff", "Owner"]
    ).exists()

    if not has_access:
        return HttpResponseForbidden(
            "You do not have permission to change online ordering."
        )

    setting, created = OnlineOrderingSetting.objects.get_or_create(
        pk=1,
        defaults={"is_accepting_orders": True}
    )

    setting.is_accepting_orders = not setting.is_accepting_orders
    setting.save()

    if setting.is_accepting_orders:
        messages.success(request, "Online ordering has been resumed.")
    else:
        messages.success(request, "Online ordering has been paused.")

    if request.user.groups.filter(name="Owner").exists():
        return redirect("owner_dashboard")

    return redirect("staff_dashboard")

@login_required(login_url="login")
def manage_menu(request):

    if not request.user.groups.filter(name="Owner").exists():
        return HttpResponseForbidden(
            "You do not have permission to manage the menu."
        )

    menu_items = MenuItem.objects.all().order_by("item_type", "name")

    return render(request, "owner/manage_menu.html", {
        "menu_items": menu_items
    })


@login_required(login_url="login")
def add_menu_item(request):

    if not request.user.groups.filter(name="Owner").exists():
        return HttpResponseForbidden(
            "You do not have permission to add menu items."
        )

    if request.method == "POST":
        form = MenuItemForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Menu item added successfully.")
            return redirect("manage_menu")

    else:
        form = MenuItemForm()

    return render(request, "owner/menu_item_form.html", {
        "form": form,
        "page_title": "Add Menu Item"
    })
    
@login_required(login_url="login")
def edit_menu_item(request, item_id):

    if not request.user.groups.filter(name="Owner").exists():
        return HttpResponseForbidden(
            "You do not have permission to edit menu items."
        )

    menu_item = get_object_or_404(MenuItem, id=item_id)

    if request.method == "POST":
        form = MenuItemForm(request.POST, instance=menu_item)

        if form.is_valid():
            form.save()
            messages.success(request, "Menu item updated successfully.")
            return redirect("manage_menu")

    else:
        form = MenuItemForm(instance=menu_item)

    return render(request, "owner/menu_item_form.html", {
        "form": form,
        "page_title": "Edit Menu Item"
    })
    
@login_required(login_url="login")
def add_staff(request):

    if not request.user.groups.filter(name="Owner").exists():
        return HttpResponseForbidden(
            "You do not have permission to add staff."
        )

    if request.method == "POST":
        form = CustomerRegistrationForm(request.POST)

        if form.is_valid():
            staff_member = form.save()

            staff_group, created = Group.objects.get_or_create(
                name="Online Staff"
            )

            staff_member.groups.add(staff_group)

            messages.success(request, "Staff account created successfully.")
            return redirect("manage_staff")

    else:
        form = CustomerRegistrationForm()

    return render(request, "owner/staff_form.html", {
        "form": form
    })
    
    
@login_required(login_url="login")
def manage_staff(request):

    if not request.user.groups.filter(name="Owner").exists():
        return HttpResponseForbidden(
            "You do not have permission to manage staff."
        )

    User = get_user_model()

    staff_members = User.objects.filter(
        groups__name="Online Staff"
    ).order_by("first_name")

    return render(request, "owner/manage_staff.html", {
        "staff_members": staff_members
    })
    
    
@login_required(login_url="login")
@require_POST
def toggle_staff_status(request, staff_id):

    if not request.user.groups.filter(name="Owner").exists():
        return HttpResponseForbidden(
            "You do not have permission to change staff status."
        )

    User = get_user_model()

    staff_member = get_object_or_404(
        User,
        id=staff_id,
        groups__name="Online Staff"
    )

    staff_member.is_active = not staff_member.is_active
    staff_member.save(update_fields=["is_active"])

    if staff_member.is_active:
        messages.success(request, "Staff account activated.")
    else:
        messages.success(request, "Staff account deactivated.")

    return redirect("manage_staff")