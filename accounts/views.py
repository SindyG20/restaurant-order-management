from django.shortcuts import render, redirect
from django.contrib.auth.models import Group
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.utils.http import url_has_allowed_host_and_scheme

from .forms import CustomerRegistrationForm

def customer_logout(request):
    logout(request)
    return redirect("menu_list")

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

            next_url = (
                request.POST.get("next")
                or request.GET.get("next")
            )

            if next_url and url_has_allowed_host_and_scheme(
               next_url,
               allowed_hosts={request.get_host()},
               require_https=request.is_secure()
            ):
               return redirect(next_url)

            if user.groups.filter(name="Owner").exists():
               return redirect("owner_dashboard")

            if user.groups.filter(name="Online Staff").exists():
               return redirect("staff_dashboard")

            return redirect("menu_list")

    else:
        form = AuthenticationForm()

    return render(request, "accounts/login.html", {
        "form": form,
        "next": request.GET.get("next", "")
    })