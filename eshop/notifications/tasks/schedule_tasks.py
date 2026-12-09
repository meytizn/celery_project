from config.celery import app
from celery.signals import task_failure
import sys
from datetime import timedelta
from celery.schedules import crontab

app.conf.beat_schedule={
    
    'task_1':{
        'task':'notifications.tasks.schedule_tasks.task_1',
        'schedule':timedelta(seconds=5)
    },

    'task_2':{
        'task':'notifications.tasks.schedule_tasks.task_2',
        'schedule':crontab(minute='*/1',hour='*',day_of_month='*',day_of_week='*',month_of_year='*'),
    },

}


@app.task(queue='tasks')
def task_1():
    print('running task 1 ')


@app.task(queue='tasks')
def task_2():
    print('running task 2 ')