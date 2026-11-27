# from celery import shared_task
# import time
# import logging

#the tasks using redis queues (celery,celery:1,celery:2,celery:3)

# private task rate limit 
# @shared_task(rate_limit='1/m')
# def task_1(queue='celery'):
#     time.sleep(3)
#     return


# @shared_task
# def task_2(queue='celery:1'):
#     time.sleep(3)
#     return


# @shared_task
# def task_3(queue='celery:2'):
#     time.sleep(3)
#     return


# @shared_task
# def task_4(queue='celery:3'):
#     time.sleep(3)
#     return




# managing error p1
# @shared_task(queue='tasks')
# def my_task():
#     try:
#         print("this is my task")
#         raise ValueError('value is not valid')
#     except error as e :
#         logging.error("an exception has been occured .")






#task trick folder used for using and creating diffrent some file tasks 