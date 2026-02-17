import os
from celery import Celery
from django.conf import settings
# set the default Django settings module for the 'celery' program.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dcelery.settings')

# create a new Celery instance
app = Celery('dcelery')

# configure the Celery instance
# namespace='CELERY' is the namespace for the Celery configuration
# django.conf:settings is the settings module for the Django project
# namespace='CELERY' is the namespace for the Celery configuration
app.config_from_object('django.conf:settings', namespace='CELERY')

# example task - celery will automatically detect and register this task
@app.task
def add_numbers():
    return

# inform Celery to look for tasks in the celery_worker app
app.autodiscover_tasks()