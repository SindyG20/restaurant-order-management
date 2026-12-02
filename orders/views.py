from django.shortcuts import render, get_object_or_404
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
    
@login_required(login_url="login")
def order_tracking(request, order_id):

    order = get_object_or_404(
        Order.objects.prefetch_related("items__menu_item"),
        id=order_id,
        customer=request.user
    )

    return render(
        request,
        "orders/order_tracking.html",
        {"order": order}
    )