from django.db import models
from django.conf import settings


class Notification(models.Model):

    class NotificationType(models.TextChoices):
        NEW_ORDER = "new_order", "New Order"
        ORDER_UPDATE = "order_update", "Order Update"

    recipient = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="notifications"
    )

    order = models.ForeignKey(
        "orders.Order",
        on_delete=models.CASCADE,
        related_name="notifications"
    )

    notification_type = models.CharField(
        max_length=20,
        choices=NotificationType.choices
    )
    
    #Notification heading
    title = models.CharField(max_length=150)
    
    #Notification details or message content
    message = models.TextField()

    is_read = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    
    #Prevents duplicate new-order notifications at database level.
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["recipient", "order"],
                condition=models.Q(notification_type="new_order"),
                name="unique_new_order_notification"
            )
        ]

    def __str__(self):
        return f"{self.title} - {self.recipient.username}"