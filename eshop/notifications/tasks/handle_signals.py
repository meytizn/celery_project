from config.celery import app
from celery.signals import task_failure
import sys

# 1
@app.task(queue='tasks')
def my_task():
    raise ValueError('task faild')

# 3
@app.task(queue='tasks')
def error_handle_task(task_id):
    sys.stdout.write(f'task id is {task_id}')


# 2 -  Signal
@task_failure.connect(sender=my_task)
def handle_my_task_failure(sender=None,task_id=None, **kwargs):
    error_handle_task.delay(task_id)

# 1
def run_task():
    my_task.delay()