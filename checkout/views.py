import uuid
from decimal import Decimal

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db import transaction

from menu.models import MenuItem
from orders.models import Order, OrderItem
from payments.models import Payment
from owner.models import OnlineOrderingSetting
from notifications.services import notify_new_order


def is_online_ordering_paused():
    setting = OnlineOrderingSetting.objects.filter(pk=1).first()

    return setting is None or not setting.is_accepting_orders

@login_required(login_url="login")
def checkout(request):
    ordering_paused = is_online_ordering_paused()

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

    return render(request, "checkout/checkout.html", {
        "cart_items": cart_items,
        "total": total,
        "ordering_paused": ordering_paused
    })
    

@login_required(login_url="login")
def payment_method(request):
    cart = request.session.get("cart", {})

    if not cart:
        return redirect("cart_detail")
    
    if is_online_ordering_paused():
        return redirect("checkout")

    if request.method == "POST":
        if is_online_ordering_paused():
            return render(request, "checkout/payment_method.html", {
                "error": "Online ordering is currently paused. Please try again later."})

        selected_method = request.POST.get("payment_method")

        if selected_method not in [
            Payment.PaymentMethod.PAYSTACK,
            Payment.PaymentMethod.CASH
        ]:
            return render(request, "checkout/payment_method.html", {
                "error": "Please select a valid payment method."
            })

        menu_items = MenuItem.objects.filter(
            id__in=cart.keys(),
            is_available=True
        )

        items_by_id = {
            str(item.id): item for item in menu_items
        }

        if len(items_by_id) != len(cart):
            return render(request, "checkout/payment_method.html", {
                "error": "Some products are no longer available. Please review your cart."
            })

        order_items = []
        total = Decimal("0.00")

        for item_id, quantity in cart.items():
            try:
                quantity = int(quantity)

                if quantity <= 0:
                    raise ValueError

                item = items_by_id[item_id]

                order_items.append({
                    "item": item,
                    "quantity": quantity
                })

                total += item.price * quantity

            except (ValueError, TypeError, KeyError):
                return render(request, "checkout/payment_method.html", {
                    "error": "Your cart contains invalid quantities. Please review your cart."
                })

        if selected_method == Payment.PaymentMethod.PAYSTACK:
            payment_status = Payment.PaymentStatus.PENDING
        else:
            payment_status = Payment.PaymentStatus.UNPAID

        with transaction.atomic():

            order = Order.objects.create(
                customer=request.user,
                order_number=f"ORD-{uuid.uuid4().hex[:12].upper()}",
                order_status="pending",
                payment_status=payment_status
            )

            for cart_item in order_items:
                OrderItem.objects.create(
                    order=order,
                    menu_item=cart_item["item"],
                    quantity=cart_item["quantity"],
                    unit_price=cart_item["item"].price
                )

            Payment.objects.create(
                order=order,
                payment_method=selected_method,
                payment_status=payment_status,
                amount=total
            )
            
        if selected_method == Payment.PaymentMethod.CASH:
            notify_new_order(order)            
            
        request.session["cart"] = {}
        
        if selected_method == Payment.PaymentMethod.PAYSTACK:
           payment = order.payments.latest("created_at")

           return redirect(
               "initialize_paystack_payment",
               payment_id=payment.id
          )

        return render(request, "checkout/order_success.html", {
            "order": order
        })

    return render(request, "checkout/payment_method.html")
