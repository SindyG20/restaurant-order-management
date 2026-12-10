from django.shortcuts import render

# Create your views here.
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Notification

from django.shortcuts import get_object_or_404, redirect
from django.views.decorators.http import require_POST

from django.http import JsonResponse



@login_required(login_url="login")
def notification_list(request):

    notifications = Notification.objects.filter(
        recipient=request.user
    ).select_related(
        "order"
    ).order_by("-created_at")

    is_owner = request.user.groups.filter(name="Owner").exists()
    is_staff = request.user.groups.filter(name="Online Staff").exists()

    return render(
        request,
        "notifications/notification_list.html",
        {
            "notifications": notifications,
            "is_owner": is_owner,
            "is_staff": is_staff,
        }
    )

    
@login_required(login_url="login")
@require_POST
def mark_as_read(request, notification_id):

    notification = get_object_or_404(
        Notification,
        id=notification_id,
        recipient=request.user
    )

    notification.is_read = True
    notification.save(update_fields=["is_read"])

    return redirect("notification_list")


@login_required(login_url="login")
def notification_updates(request):

    notifications = Notification.objects.filter(
        recipient=request.user
    ).select_related(
        "order"
    ).order_by("-created_at")[:20]

    data = [
        {
            "id": notification.id,
            "title": notification.title,
            "message": notification.message,
            "order_number": notification.order.order_number,
            "is_read": notification.is_read,
            "created_at": notification.created_at.isoformat(),
        }
        for notification in notifications
    ]

    return JsonResponse({
        "notifications": data,
        "unread_count": Notification.objects.filter(
            recipient=request.user,
            is_read=False
        ).count()
    })