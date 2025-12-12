from django.db.models.signals import post_save
from django.contrib.auth.models import User, Group
from django.dispatch import receiver
from django.core.mail import send_mail
from django.conf import settings
from .tasks import send_new_post_email_task
from .models import Post


@receiver(post_save, sender=User)
def send_welcome_email_and_add_to_common(sender, instance, created, **kwargs):
    """Отправляем приветственное письмо и добавляем пользователя в группу common"""
    if created:
        #  Отправляем письмо
        send_mail(
            'Добро пожаловать!',
            f'Здравствуйте, {instance.username}! Спасибо за регистрацию в нашем новостном приложении.',
            'admin@newsproject.com',
            [instance.email],
        )

        #  Добавляем пользователя в группу common
        group, _ = Group.objects.get_or_create(name='common')
        instance.groups.add(group)


@receiver(post_save, sender=Post)
def send_new_post_notification(sender, instance, created, **kwargs):
    """Отправляем уведомления подписчикам при создании новой статьи"""
    if created:
        send_new_post_email_task.delay(instance.id)

