from django.shortcuts import render
from django.views.generic import ListView, DetailView
from .models import Post, Category
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import UpdateView
from django.contrib.auth.models import User
from django.urls import reverse_lazy
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group

class PostListView(ListView):
    model = Post
    template_name = 'news/home.html'
    context_object_name = 'posts'


class PostDetailView(DetailView):
    model = Post
    template_name = 'news/post_detail.html'
    context_object_name = 'post'


def subscribe(request, pk):
    category = get_object_or_404(Category, id=pk)
    category.subscribers.add(request.user)
    return redirect('category_detail', pk=pk)


def unsubscribe(request, pk):
    category = get_object_or_404(Category, id=pk)
    category.subscribers.remove(request.user)
    return redirect('category_detail', pk=pk)


class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = User
    fields = ['first_name', 'last_name', 'email']
    template_name = 'profile_edit.html'
    success_url = reverse_lazy('profile_edit')

    def get_object(self, queryset=None):
        return self.request.user

@login_required
def become_author(request):
    author_group, _ = Group.objects.get_or_create(name='authors')
    request.user.groups.add(author_group)
    return redirect('profile_edit')
# Create your views here.
