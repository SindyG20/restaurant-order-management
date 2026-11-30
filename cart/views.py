from decimal import Decimal
from django.shortcuts import render
from menu.models import MenuItem
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST


def cart_detail(request):
    cart = request.session.get("cart", {})

    cart_items = []
    total = Decimal("0.00")

    for item_id, quantity in cart.items():
        try:
            item = MenuItem.objects.get(
                id=item_id,
                is_available=True
            )

            quantity = int(quantity)
            subtotal = item.price * quantity

            cart_items.append({
                "item": item,
                "quantity": quantity,
                "subtotal": subtotal
            })

            total += subtotal

        except MenuItem.DoesNotExist:
            continue

    return render(request, "cart/cart_detail.html", {
        "cart_items": cart_items,
        "total": total
    })
    
    
@require_POST
def add_to_cart(request, item_id):
    item = get_object_or_404(
        MenuItem,
        id=item_id,
        is_available=True
    )

    cart = request.session.get("cart", {})

    item_id = str(item.id)

    cart[item_id] = cart.get(item_id, 0) + 1

    request.session["cart"] = cart

    return redirect("cart_detail")

@require_POST
def update_cart(request, item_id):
    item = get_object_or_404(
        MenuItem,
        id=item_id
    )

    cart = request.session.get("cart", {})

    item_id = str(item.id)

    quantity = int(request.POST.get("quantity", 1))

    if quantity > 0 and item.is_available:
        cart[item_id] = quantity
    else:
        cart.pop(item_id, None)

    request.session["cart"] = cart

    return redirect("cart_detail")