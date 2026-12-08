
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.contrib import messages
from django.contrib.auth.models import User

from posts.models import Post
from posts.forms import PostForm

from .forms import RegistrationForm, UserProfileForm
from .models import UserProfile


def register_view(request):

    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            UserProfile.objects.get_or_create(user=user)

            login(request, user)

            messages.success(request, "Account created successfully!")

            return redirect('home')

    else:
        form = RegistrationForm()

    return render(request, 'users/register.html', {
        'form': form
    })


def login_view(request):

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            messages.success(request, "Login successful!")

            return redirect('home')

    else:
        form = AuthenticationForm()

    return render(request, 'users/login.html', {
        'form': form
    })


@login_required(login_url='login')
@require_POST
def logout_view(request):

    logout(request)

    messages.success(request, "You have logged out successfully.")

    return redirect('login')


@login_required(login_url='login')
def home_view(request):

    posts = Post.objects.all().order_by('-created_at')
    form = PostForm()

    return render(request, 'users/home.html', {
        'posts': posts,
        'form': form
    })


@login_required(login_url='login')
def edit_profile(request):

    profile, created = UserProfile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':

        form = UserProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():
            form.save()

            messages.success(request, "Profile updated successfully!")

            return redirect('profile')

    else:
        form = UserProfileForm(instance=profile)

    return render(request, 'users/edit_profile.html', {
        'form': form
    })


@login_required(login_url='login')
def profile_view(request, username=None):

    if username:
        profile_user = get_object_or_404(User, username=username)
    else:
        profile_user = request.user

    profile, created = UserProfile.objects.get_or_create(
        user=profile_user
    )

    user_posts = Post.objects.filter(
        author=profile_user
    ).order_by('-created_at')

    return render(request, 'users/profile.html', {
        'profile_user': profile_user,
        'profile': profile,
        'user_posts': user_posts
    })
