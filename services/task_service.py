from database.db import *

def add_task(user_id, task, deadline="No deadline"):
    add_task_db(user_id, task, deadline)

def get_tasks(user_id):
    return get_tasks_db(user_id)

def delete_task(task_id, user_id):
    delete_task_db(task_id, user_id)

def mark_done(task_id, user_id):
    mark_done_db(task_id, user_id)

def get_stats(user_id):
    return stats_db(user_id)
