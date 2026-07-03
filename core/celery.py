import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')

from datetime import timedelta

app = Celery('core')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.conf.worker_pool = 'solo'
app.conf.broker_connection_retry_on_startup = True
app.conf.timezone = 'Asia/Bishkek'
app.conf.beat_schedule = {
    'log-every-5-minutes': {
        'task': 'apps.blog.tasks.log_periodic_message',
        'schedule': timedelta(minutes=5),
    },
}
app.autodiscover_tasks()