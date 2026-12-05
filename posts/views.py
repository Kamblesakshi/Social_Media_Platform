
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Post
from .forms import PostForm, CommentForm


@login_required(login_url='login')
def create_post(request):

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)

        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()

            return redirect('home')

    else:
        form = PostForm()

    posts = Post.objects.all()

    return render(request, 'users/home.html', {
        'form': form,
        'posts': posts
    })



@login_required(login_url='login')
def like_post(request, post_id):
    if request.method == 'POST':
        post = get_object_or_404(Post, id=post_id)

        if post.likes.filter(id=request.user.id).exists():
            post.likes.remove(request.user)

        else:
            post.likes.add(request.user)

            # Create notification for post owner
            if post.author != request.user:
                from notifications.models import Notification

                Notification.objects.create(
                    recipient=post.author,
                    sender=request.user,
                    notification_type='like',
                    message=f'{request.user.username} liked your post.',
                    post=post
                )

    return redirect('home')



@login_required(login_url='login')

@login_required(login_url='login')
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == 'POST':
        form = CommentForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()

            # Create notification for post owner
            if post.author != request.user:
                from notifications.models import Notification

                Notification.objects.create(
                    recipient=post.author,
                    sender=request.user,
                    notification_type='comment',
                    message=f'{request.user.username} commented on your post.',
                    post=post
                )

    return redirect('home')

