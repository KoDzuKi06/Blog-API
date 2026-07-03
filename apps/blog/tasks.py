import logging

from celery import shared_task
from django.conf import settings
from django.core.mail import send_mail

logger = logging.getLogger(__name__)


@shared_task
def send_welcome_email_task(user_email):
    if not user_email:
        logger.warning('Welcome email skipped: empty email address')
        return False

    if settings.EMAIL_BACKEND == 'django.core.mail.backends.console.EmailBackend':
        logger.info('Using console email backend for %s', user_email)
    elif not settings.EMAIL_HOST_USER or not settings.EMAIL_HOST_PASSWORD:
        logger.error('SMTP credentials are missing. Set EMAIL_HOST_USER and EMAIL_HOST_PASSWORD')
        return False

    try:
        send_mail(
            subject='Добро пожаловать!',
            message=f'Привет, {user_email}! Твой аккаунт успешно создан',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[user_email],
            fail_silently=False,
        )
        logger.info('Welcome email sent to %s', user_email)
        return True
    except Exception:
        logger.exception('Welcome email failed for %s', user_email)
        raise


@shared_task
def log_periodic_message():
    logger.info('Celery beat task executed every 5 minutes.')
    return 'periodic log recorded'