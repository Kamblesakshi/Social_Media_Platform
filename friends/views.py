
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db import models

from .models import FriendRequest
from notifications.models import Notification


@login_required(login_url='login')
def search_users(request):
    query = request.GET.get('q', '')

    users = User.objects.exclude(id=request.user.id)

    if query:
        users = users.filter(username__icontains=query)

    user_results = []

    for user in users:
        sent_request = FriendRequest.objects.filter(
            sender=request.user,
            receiver=user,
            status='pending'
        ).exists()

        received_request = FriendRequest.objects.filter(
            sender=user,
            receiver=request.user,
            status='pending'
        ).exists()

        already_friends = (
            FriendRequest.objects.filter(
                sender=request.user,
                receiver=user,
                status='accepted'
            ).exists()
            or
            FriendRequest.objects.filter(
                sender=user,
                receiver=request.user,
                status='accepted'
            ).exists()
        )

        user_results.append({
            'user': user,
            'sent_request': sent_request,
            'received_request': received_request,
            'already_friends': already_friends
        })

    return render(request, 'friends/search_users.html', {
        'user_results': user_results,
        'query': query
    })


@login_required(login_url='login')
def send_friend_request(request, user_id):
    if request.method == 'POST':
        receiver = get_object_or_404(User, id=user_id)

        if receiver == request.user:
            messages.error(request, "You cannot send a request to yourself.")

        elif (
            FriendRequest.objects.filter(
                sender=request.user,
                receiver=receiver,
                status='accepted'
            ).exists()
            or FriendRequest.objects.filter(
                sender=receiver,
                receiver=request.user,
                status='accepted'
            ).exists()
        ):
            messages.info(request, "You are already friends.")

        elif FriendRequest.objects.filter(
            sender=receiver,
            receiver=request.user,
            status='pending'
        ).exists():
            messages.info(
                request,
                "This user has already sent you a request."
            )

        else:
            existing_request = FriendRequest.objects.filter(
                sender=request.user,
                receiver=receiver
            ).first()

            if existing_request:
                if existing_request.status == 'pending':
                    messages.info(
                        request,
                        "Friend request already sent."
                    )
                else:
                    existing_request.status = 'pending'
                    existing_request.save()

                    messages.success(
                        request,
                        "Friend request sent successfully!"
                    )

                    Notification.objects.create(
                        recipient=receiver,
                        sender=request.user,
                        notification_type='friend_request',
                        message=f'{request.user.username} sent you a friend request.'
                    )

            else:
                FriendRequest.objects.create(
                    sender=request.user,
                    receiver=receiver
                )

                messages.success(
                    request,
                    "Friend request sent successfully!"
                )

                Notification.objects.create(
                    recipient=receiver,
                    sender=request.user,
                    notification_type='friend_request',
                    message=f'{request.user.username} sent you a friend request.'
                )

    return redirect('search_users')


@login_required(login_url='login')
def friend_requests(request):
    received_requests = FriendRequest.objects.filter(
        receiver=request.user,
        status='pending'
    )

    sent_requests = FriendRequest.objects.filter(
        sender=request.user,
        status='pending'
    )

    return render(request, 'friends/friend_requests.html', {
        'requests': received_requests,
        'sent_requests': sent_requests
    })


@login_required(login_url='login')
def accept_friend_request(request, request_id):
    if request.method == 'POST':
        friend_request = get_object_or_404(
            FriendRequest,
            id=request_id,
            receiver=request.user,
            status='pending'
        )

        friend_request.status = 'accepted'
        friend_request.save()

        # Notify the original sender
        Notification.objects.create(
            recipient=friend_request.sender,
            sender=request.user,
            notification_type='friend_accept',
            message=f'{request.user.username} accepted your friend request.'
        )

        messages.success(request, "Friend request accepted.")

    return redirect('friend_requests')


@login_required(login_url='login')
def reject_friend_request(request, request_id):
    if request.method == 'POST':
        friend_request = get_object_or_404(
            FriendRequest,
            id=request_id,
            receiver=request.user,
            status='pending'
        )

        friend_request.status = 'rejected'
        friend_request.save()

        messages.success(request, "Friend request rejected.")

    return redirect('friend_requests')


@login_required(login_url='login')
def friends_list(request):
    accepted_requests = FriendRequest.objects.filter(
        status='accepted'
    ).filter(
        models.Q(sender=request.user) |
        models.Q(receiver=request.user)
    )

    friends = []

    for friend_request in accepted_requests:
        if friend_request.sender == request.user:
            friends.append(friend_request.receiver)
        else:
            friends.append(friend_request.sender)

    return render(request, 'friends/friends_list.html', {
        'friends': friends
    })
