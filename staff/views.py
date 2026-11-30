from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from orders.models import Order


@login_required(login_url="login")
def dashboard(request):

    has_access = request.user.groups.filter(
        name__in=["Online Staff", "Owner"]
    ).exists()

    if not has_access:
        return HttpResponseForbidden(
            "You do not have permission to access this dashboard."
        )

    orders = Order.objects.select_related(
        "customer"
    ).prefetch_related(
        "items__menu_item"
    ).order_by("-created_at")

    return render(request, "staff/dashboard.html", {
        "orders": orders
   })