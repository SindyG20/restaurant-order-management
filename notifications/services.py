from django.contrib.auth import get_user_model
from .models import Notification


def notify_new_order(order):

    User = get_user_model()

    recipients = list(
        User.objects.filter(
            groups__name="Online Staff",
            is_active=True
        ).distinct()
    )

    recipients.append(order.customer)

    for recipient in recipients:

        Notification.objects.get_or_create(
            recipient=recipient,
            order=order,
            notification_type=Notification.NotificationType.NEW_ORDER,
            defaults={
                "title": "New Order",
                "message": (
                    f"Order {order.order_number} "
                    "is ready for processing."
                )
            }
        )