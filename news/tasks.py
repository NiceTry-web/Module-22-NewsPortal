from celery import shared_task
from django.core.mail import send_mail
from django.utils import timezone
from datetime import timedelta
from .models import Subscriber, News

@shared_task
def send_news_notification(news_id):
    news = News.objects.get(id=news_id)
    subscribers = Subscriber.objects.all()
    emails = [s.email for s in subscribers]
    send_mail(
        subject=f'Новая новость: {news.title}',
        message=news.content,
        from_email='admin@newsportal.com',
        recipient_list=emails,
        fail_silently=False,
    )

@shared_task
def send_weekly_newsletter():
    week_ago = timezone.now() - timedelta(days=7)
    recent_news = News.objects.filter(created_at__gte=week_ago)
    if not recent_news.exists():
        return
    content = '\n\n'.join([f"{n.title}\n{n.content}" for n in recent_news])
    subscribers = Subscriber.objects.all()
    emails = [s.email for s in subscribers]
    send_mail(
        subject='Еженедельная подборка новостей',
        message=content,
        from_email='admin@newsportal.com',
        recipient_list=emails,
        fail_silently=False,
    )
