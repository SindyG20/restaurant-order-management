from django.db import models

# Create your models here.
class ItemType(models.TextChoices):
        DAGWOOD = "dagwood", "Dagwood"
        EXTRA = "extra", "Extra"
        KOTA = "kota", "Kota"
        CHIPS = "chips", "Chips"
        
class MenuItem(models.Model):
    name = models.CharField(
        max_length = 100
    )
    
    description = models.TextField(
        max_length = 500,
        blank = True
    )
    
    item_type = models.CharField(
        max_length = 20,
        choices = ItemType.choices
    )
    
    price = models.DecimalField(
        max_digits = 6,
        decimal_places = 2
    )
    
    created_at = models.DateTimeField(auto_now_add = True)
    
    is_available = models.BooleanField(default = True)
    
    def __str__(self):
        return self.name
    
   