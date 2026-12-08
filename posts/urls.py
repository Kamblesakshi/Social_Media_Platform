
from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_post, name='create_post'),
    path('like/<int:post_id>/', views.like_post, name='like_post'),
    path('comment/<int:post_id>/', views.add_comment, name='add_comment'),
    path('delete/<int:post_id>/', views.delete_post, name='delete_post'),
    path('edit/<int:post_id>/', views.edit_post, name='edit_post'),
    path('comment/delete/<int:comment_id>/', views.delete_comment, name='delete_comment'),
    path('comment/edit/<int:comment_id>/', views.edit_comment, name='edit_comment'),
    path('reply/<int:comment_id>/', views.add_reply, name='add_reply'),
    path('reply/edit/<int:reply_id>/', views.edit_reply, name='edit_reply'),
    path('reply/delete/<int:reply_id>/', views.delete_reply, name='delete_reply'),
    path('share/<int:post_id>/', views.share_post, name='share_post'),
]
