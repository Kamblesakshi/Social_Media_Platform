
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from .models import Post, Comment, Reply, Share
from .forms import PostForm, CommentForm


# Create Post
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

    posts = Post.objects.all().order_by('-created_at')

    return render(request, 'users/home.html', {
        'form': form,
        'posts': posts
    })


# Like / Unlike Post
@login_required(login_url='login')
@require_POST
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if post.likes.filter(id=request.user.id).exists():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)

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


# Add Comment
@login_required(login_url='login')
@require_POST
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    form = CommentForm(request.POST)

    if form.is_valid():
        comment = form.save(commit=False)
        comment.post = post
        comment.author = request.user
        comment.save()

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


# Delete Post
@login_required(login_url='login')
@require_POST
def delete_post(request, post_id):
    post = get_object_or_404(
        Post,
        id=post_id,
        author=request.user
    )

    post.delete()
    return redirect('home')


# Edit Post
@login_required(login_url='login')
def edit_post(request, post_id):
    post = get_object_or_404(
        Post,
        id=post_id,
        author=request.user
    )

    if request.method == 'POST':
        form = PostForm(
            request.POST,
            request.FILES,
            instance=post
        )

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = PostForm(instance=post)

    return render(request, 'posts/edit_post.html', {
        'form': form,
        'post': post
    })


# Delete Comment
@login_required(login_url='login')
@require_POST
def delete_comment(request, comment_id):
    comment = get_object_or_404(
        Comment,
        id=comment_id,
        author=request.user
    )

    comment.delete()
    return redirect('home')


# Edit Comment
@login_required(login_url='login')
@require_POST
def edit_comment(request, comment_id):
    comment = get_object_or_404(
        Comment,
        id=comment_id,
        author=request.user
    )

    content = request.POST.get('content', '').strip()

    if content:
        comment.content = content
        comment.save()

    return redirect('home')


# Add Reply to Comment
@login_required(login_url='login')
@require_POST
def add_reply(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)

    content = request.POST.get('content', '').strip()

    if content:
        Reply.objects.create(
            comment=comment,
            author=request.user,
            content=content
        )

        if comment.author != request.user:
            from notifications.models import Notification

            Notification.objects.create(
                recipient=comment.author,
                sender=request.user,
                notification_type='reply',
                message=f'{request.user.username} replied to your comment.',
                post=comment.post
            )

    return redirect('home')


# Edit Reply
@login_required(login_url='login')
@require_POST
def edit_reply(request, reply_id):
    reply = get_object_or_404(
        Reply,
        id=reply_id,
        author=request.user
    )

    content = request.POST.get('content', '').strip()

    if content:
        reply.content = content
        reply.save()

    return redirect('home')


# Delete Reply
@login_required(login_url='login')
@require_POST
def delete_reply(request, reply_id):
    reply = get_object_or_404(
        Reply,
        id=reply_id,
        author=request.user
    )

    reply.delete()
    return redirect('home')


# Share Post
@login_required(login_url='login')
@require_POST
def share_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    Share.objects.get_or_create(
        post=post,
        shared_by=request.user
    )

    return redirect('home')
