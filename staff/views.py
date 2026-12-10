from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from orders.models import Order
from django.views.decorators.http import require_POST
from django.contrib import messages
from payments.models import Payment
from owner.models import OnlineOrderingSetting
from notifications.models import Notification
from django.db import transaction

def notify_customer_order_update(order):

    status_messages = {
        Order.OrderStatus.PREPARING: (
            "Your order is being prepared."
        ),
        Order.OrderStatus.READY: (
            "Your order is ready for collection."
        ),
        Order.OrderStatus.CANCELLED: (
            "Your order has been cancelled."
        ),
        Order.OrderStatus.REJECTED: (
            "Unfortunately, your order was rejected."
        ),
    }

    message = status_messages.get(order.order_status)

    if not message:
        return

    Notification.objects.create(
        recipient=order.customer,
        order=order,
        notification_type=Notification.NotificationType.ORDER_UPDATE,
        title="Order Update",
        message=message
    )



@login_required(login_url="login")
def dashboard(request):

    has_access = request.user.groups.filter(
        name__in=["Online Staff", "Owner"]
    ).exists()

    if not has_access:
        return HttpResponseForbidden(
            "You do not have permission to access this dashboard."
        )

    orders = list(
        Order.objects.select_related(
            "customer"
        ).prefetch_related(
            "items__menu_item",
            "payments"
        ).order_by("-created_at")
    )

    for order in orders:
        order.total_amount = sum(
            item.get_subtotal() for item in order.items.all()
        )

    order_sections = [
        {
            "title": "Pending Orders",
            "orders": [o for o in orders if o.order_status == "pending"],
        },
        {
            "title": "Preparing Orders",
            "orders": [o for o in orders if o.order_status == "preparing"],
        },
        {
            "title": "Ready for Collection",
            "orders": [o for o in orders if o.order_status == "ready"],
        },
        {
            "title": "Collected Orders",
            "orders": [o for o in orders if o.order_status == "collected"],
        },
        {
            "title": "Cancelled / Rejected Orders",
            "orders": [
                o for o in orders
                if o.order_status in ["cancelled", "rejected"]
            ],
        },
    ]

    ordering_setting, created = OnlineOrderingSetting.objects.get_or_create(
        pk=1,
        defaults={"is_accepting_orders": True}
    )

    return render(request, "staff/dashboard.html", {
        "order_sections": order_sections,
        "ordering_setting": ordering_setting,
        "total_orders": len(orders),
    })


@login_required(login_url="login")
@require_POST
def update_order_status(request, order_id):

    has_access = request.user.groups.filter(
        name="Online Staff"
    ).exists()

    if not has_access:
        return HttpResponseForbidden(
            "You do not have permission to update orders."
        )

    order = get_object_or_404(Order, id=order_id)

    new_status = request.POST.get("order_status")

    allowed_transitions = {
        Order.OrderStatus.PENDING: [
            Order.OrderStatus.PREPARING,
            Order.OrderStatus.REJECTED,
            Order.OrderStatus.CANCELLED,
        ],
        Order.OrderStatus.PREPARING: [
            Order.OrderStatus.READY,
            Order.OrderStatus.CANCELLED,
        ],
        Order.OrderStatus.READY: [
            Order.OrderStatus.COLLECTED,
        ],
    }

    if new_status not in allowed_transitions.get(
        order.order_status, []
    ):
        messages.error(request, "Invalid order status change.")
        return redirect("staff_dashboard")

    order.order_status = new_status
    order.save(update_fields=["order_status"])
    
    notify_customer_order_update(order)

    messages.success(
        request,
        f"Order {order.order_number} updated successfully."
    )

    return redirect("staff_dashboard")

@login_required(login_url="login")
@require_POST
def mark_payment_received(request, order_id):

    has_access = request.user.groups.filter(
        name="Online Staff"
    ).exists()

    if not has_access:
        return HttpResponseForbidden(
            "You do not have permission to update payments."
        )

    order = get_object_or_404(Order, id=order_id)

    payment = order.payments.filter(
        payment_method=Payment.PaymentMethod.CASH,
        payment_status=Payment.PaymentStatus.UNPAID
    ).first()

    if not payment:
        messages.error(
            request,
            "No unpaid Pay on Collection payment was found."
        )
        return redirect("staff_dashboard")

    with transaction.atomic():

        payment.payment_status = Payment.PaymentStatus.SUCCESSFUL
        payment.save(update_fields=["payment_status", "updated_at"])

        order.payment_status = Payment.PaymentStatus.SUCCESSFUL
        order.save(update_fields=["payment_status"])

    messages.success(
        request,
        f"Payment for order {order.order_number} recorded successfully."
    )

    return redirect("staff_dashboard")
