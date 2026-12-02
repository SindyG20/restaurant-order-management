from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from .models import Order


@login_required(login_url="login")
def order_history(request):

    orders = Order.objects.filter(
        customer=request.user
    ).prefetch_related(
        "items__menu_item"
    ).order_by("-created_at")

    return render(
        request,
        "orders/order_history.html",
        {"orders": orders}
    )