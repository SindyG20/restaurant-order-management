from django.db import models


class OnlineOrderingSetting(models.Model):

    is_accepting_orders = models.BooleanField(default=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return (
            "Online Ordering Active"
            if self.is_accepting_orders
            else "Online Ordering Paused"
        )