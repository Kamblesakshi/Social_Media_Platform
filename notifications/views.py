
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Notification


@login_required(login_url='login')
def notification_list(request):
    notifications = Notification.objects.filter(
        recipient=request.user
    )

    unread_count = notifications.filter(is_read=False).count()

    return render(request, 'notifications/notification_list.html', {
        'notifications': notifications,
        'unread_count': unread_count
    })


@login_required(login_url='login')
def mark_as_read(request, notification_id):
    if request.method == 'POST':
        notification = get_object_or_404(
            Notification,
            id=notification_id,
            recipient=request.user
        )

        notification.is_read = True
        notification.save()

    return redirect('notification_list')


@login_required(login_url='login')
def mark_all_as_read(request):
    if request.method == 'POST':
        Notification.objects.filter(
            recipient=request.user,
            is_read=False
        ).update(is_read=True)

    return redirect('notification_list')
