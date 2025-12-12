from django.core.management.base import BaseCommand
from django.utils import timezone
from django.core.mail import send_mail
from news.models import Category, Post
from datetime import timedelta

class Command(BaseCommand):
    help = 'Отправка еженедельной рассылки подписчикам категорий'

    def handle(self, *args, **kwargs):
        now = timezone.now()
        week_ago = now - timedelta(days=7)

        categories = Category.objects.all()
        for category in categories:
            posts = Post.objects.filter(category=category, created_at__gte=week_ago)
            if posts.exists() and category.subscribers.exists():
                for user in category.subscribers.all():
                    post_list = "\n".join(
                        [f"{post.title} — http://127.0.0.1:8000{post.get_absolute_url()}" for post in posts]
                    )
                    send_mail(
                        f'Новые статьи за неделю в категории "{category.name}"',
                        f'Привет, {user.username}!\n\nЗа последнюю неделю появились новые статьи:\n\n{post_list}',
                        'admin@newsproject.com',  # или EMAIL_HOST_USER
                        [user.email],
                        fail_silently=False,
                    )
        self.stdout.write(self.style.SUCCESS('Еженедельная рассылка отправлена!'))
