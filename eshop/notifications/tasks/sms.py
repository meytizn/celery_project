from celery import shared_task
from config.celery import app
from celery import group

# retry algoritem and app decoreator
@app_task(queue='tasks',autoretry_for=(ConnectionError,),default_retry_delay=5,retry_kwargs={'max_retries':5})
def send_sms_to_user():
    print("sms connection Error Retrieing in 5 times in every 5 seconds .....  ")



# handeling error in group

phone_number=[
    '09386520680',
    '09031204506',
    '03685452356'
]


@app.task(queue='tasks')
def send_sms_welcome_to_user(phone_number:str):

    if phone_number.startswith('0903'):
        raised ValueError('invalid phone starts with 0903')
    return f'welcome message sent to {phone_number}'



def handel_tasks(result):

    if result.successful():
        print(f'task completed:{result.get()}')

    elif result.faild()and isinstance(result.result,ValueError):
        print(f'task faild:{result.result}')
    
    elif result.status=='REVOKED':
        print(f'task was REVOKED:{result.id}')




def run_tasks():
    task_group=group(send_sms_welcome_to_user.s(number)for number in phone_number)
    result_group=task_group.apply_async()
    result_group.get(disable_sync_subtasks=False,propagate=False)

    for result in result_group:
        handle_result(result)



# the end of handeling error in group