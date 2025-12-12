from django.urls import path
from .views import (
    PostListView, PostDetailView,
    ProfileUpdateView, become_author
)

urlpatterns = [
    path('', PostListView.as_view(), name='home'),
    path('post/<int:pk>/', PostDetailView.as_view(), name='post_detail'),


    path('profile/', ProfileUpdateView.as_view(), name='profile_edit'),


    path('become_author/', become_author, name='become_author'),
]