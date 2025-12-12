from datetime import timedelta
from django.utils import timezone
from django.core.mail import send_mail
from celery import shared_task
from django.conf import settings
from .models import Category, Post


@shared_task
def send_weekly_digest_task():
    last_week = timezone.now() - timedelta(days=7)
    for category in Category.objects.all():
        posts = Post.objects.filter(category=category, created_at__gte=last_week)
        if posts.exists():
            for user in category.subscribers.exclude(email='').all():
                message = "\n".join(
                    [f"- {p.title}: http://127.0.0.1:8000{p.get_absolute_url()}" for p in posts]
                )
                send_mail(
                    f'Новости недели в категории {category.name}',
                    f'Здравствуйте, {user.username}!\n\nВот новые статьи этой недели:\n\n{message}',
                    settings.DEFAULT_FROM_EMAIL,
                    [user.email],
                    fail_silently=False,
                )


@shared_task
def send_new_post_email_task(post_id):
    post = Post.objects.get(id=post_id)
    category = post.category
    subscribers = category.subscribers.exclude(email='').all()
    for user in subscribers:
        send_mail(
            f'Новая статья в категории {category.name}: {post.title}',
            f'Читать: http://127.0.0.1:8000{post.get_absolute_url()}',
            settings.DEFAULT_FROM_EMAIL,
            [user.email],
            fail_silently=False,
        )