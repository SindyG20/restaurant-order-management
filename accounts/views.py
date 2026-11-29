from django.shortcuts import render, redirect
from django.contrib.auth.models import Group
from .forms import CustomerRegistrationForm
from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout


def customer_logout(request):
    logout(request)
    return redirect("login")

def register(request):

    if request.method == "POST":
        form = CustomerRegistrationForm(request.POST)

        if form.is_valid():
            customer = form.save()

            customer_group, created = Group.objects.get_or_create(
                name="Customer"
            )

            customer.groups.add(customer_group)

            return redirect("login")

    else:
        form = CustomerRegistrationForm()

    return render(request, "accounts/register.html", {
        "form": form
    })
    
def customer_login(request):

    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            return redirect("register")

    else:
        form = AuthenticationForm()

    return render(request, "accounts/login.html", {
        "form": form
    })