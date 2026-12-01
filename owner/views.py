from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.http import HttpResponseForbidden

from .models import OnlineOrderingSetting


@login_required(login_url="login")
@login_required(login_url="login")
def dashboard(request):

    has_access = request.user.groups.filter(
        name="Owner"
    ).exists()

    if not has_access:
        return HttpResponseForbidden(
            "You do not have permission to access this dashboard."
        )

    setting, created = OnlineOrderingSetting.objects.get_or_create(
        pk=1,
        defaults={"is_accepting_orders": True}
    )

    return render(request, "owner/dashboard.html", {
        "ordering_setting": setting
    })


@login_required(login_url="login")
@require_POST
def toggle_online_ordering(request):

    has_access = request.user.groups.filter(
        name__in=["Online Staff", "Owner"]
    ).exists()

    if not has_access:
        return HttpResponseForbidden(
            "You do not have permission to change online ordering."
        )

    setting, created = OnlineOrderingSetting.objects.get_or_create(
        pk=1,
        defaults={"is_accepting_orders": True}
    )

    setting.is_accepting_orders = not setting.is_accepting_orders
    setting.save()

    if setting.is_accepting_orders:
        messages.success(request, "Online ordering has been resumed.")
    else:
        messages.success(request, "Online ordering has been paused.")

    if request.user.groups.filter(name="Owner").exists():
        return redirect("owner_dashboard")

    return redirect("staff_dashboard")