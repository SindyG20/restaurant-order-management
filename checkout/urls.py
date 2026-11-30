#Connects the browers address and the views.py

from django.urls import path
from . import views

urlpatterns = [
    path("", views.checkout, name="checkout"),
    path("payment-method/", views.payment_method, name="payment_method"),
]

