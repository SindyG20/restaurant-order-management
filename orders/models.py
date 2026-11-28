from django.db import models
from django.conf import settings

#Define our database tables
# Create your models here.
class Order(models.Model):

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name = "orders"
    )
    
    order_number = models.CharField(
        max_length = 20,
        unique = True
    )
    
    order_status = models.CharField(
        max_length = 20,
        default = "pending"
    )
    
    payment_status = models.CharField(
        max_length = 20,
        default = "unpaid"
    )
    
    created_at = models.DateTimeField(auto_now_add = True)
    
    
        

