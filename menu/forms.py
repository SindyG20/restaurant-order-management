
from django import forms
from .models import MenuItem


class MenuItemForm(forms.ModelForm):

    item_type = forms.CharField(
        max_length=50,
        label="Item Category",
        widget=forms.TextInput(attrs={
            "placeholder": "e.g. Burgers, Drinks, Sandwiches"
        })
    )

    class Meta:
        model = MenuItem
        fields = [
            "name",
            "description",
            "item_type",
            "price",
            "image",
            "is_available"
        ]
