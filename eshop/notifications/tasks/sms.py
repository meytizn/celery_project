from celery import shared_task
from config.celery import app


# retry algoritem and app decoreator
@app_task(queue='tasks',autoretry_for=(ConnectionError,),default_retry_delay=5,retry_kwargs={'max_retries':5})
def send_sms_to_user():
    print("sms connection Error Retrieing in 5 times in every 5 seconds .....  ")