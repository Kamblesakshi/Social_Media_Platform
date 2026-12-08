
from django.contrib import admin
from django.urls import path, include

from users import views as user_views

from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),

    # Home Page
    path('', user_views.home_view, name='home'),

    # Users
    path('users/', include('users.urls')),

    # Posts
    path('posts/', include('posts.urls')),

    # Friends
    path('friends/', include('friends.urls')),

    # Notifications
    path('notifications/', include('notifications.urls')),
]


if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
