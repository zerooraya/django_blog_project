from django.urls import path
from . import views
from .views import (
    PostListView, PostDetailView, PostCreateView,
    PostUpdateView, PostDeleteView, UserPostListView, TagPostListView
)

urlpatterns = [
    path('', PostListView.as_view(), name='blog-home'),
    path('about/', views.about, name='blog-about'),
    path('search/', views.search, name='post-search'),
    path('bookmarks/', views.bookmarked_posts, name='bookmarked-posts'),

    # Post CRUD — Corey tutorial lesson 10
    path('post/new/', PostCreateView.as_view(), name='post-create'),
    path('post/<int:pk>/', PostDetailView.as_view(), name='post-detail'),
    path('post/<int:pk>/update/', PostUpdateView.as_view(), name='post-update'),
    path('post/<int:pk>/delete/', PostDeleteView.as_view(), name='post-delete'),

    # AJAX endpoints for like/bookmark
    path('post/<int:pk>/like/', views.like_post, name='post-like'),
    path('post/<int:pk>/bookmark/', views.bookmark_post, name='post-bookmark'),

    # Comments
    path('comment/<int:pk>/delete/', views.delete_comment, name='comment-delete'),

    # Filter views
    path('user/<str:username>/', UserPostListView.as_view(), name='user-posts'),
    path('tag/<slug:slug>/', TagPostListView.as_view(), name='posts-by-tag'),
]
