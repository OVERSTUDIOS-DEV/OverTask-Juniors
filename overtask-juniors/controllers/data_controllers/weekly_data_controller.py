from config import WEEKLY_DATA_PATH
from json import load, dump
from helpers import get_actual_week, get_current_date
from .general_data_controller import record_new_task

# This function stores a new task into the weekly data of the app
def store_new_task(title, details, deadline, note):
    with open(WEEKLY_DATA_PATH, "r+", encoding="utf-8") as weekly_data:
        actual_weekly_data = load(weekly_data)
        actual_week = "week" + str(get_actual_week())
        number_of_tasks = len(actual_weekly_data[actual_week])
        new_task = {"title" : title,
                    "details" : details,
                    "deadline" : deadline,
                    "note" : note,
                    "created_date" : get_current_date(),
                    "is done" : False}
        
        actual_weekly_data[actual_week][f"task{number_of_tasks + 1}"] = new_task
        weekly_data.seek(0)
        dump(actual_weekly_data, weekly_data, indent=4, ensure_ascii=False)
        weekly_data.truncate()
    record_new_task()

# This function updates the parameter "is done" of a task when it's completed 
def complete_a_task_and_update_weekly_data(task_to_show):
    with open(WEEKLY_DATA_PATH, "r+", encoding="utf-8") as weekly_data:
        actual_weekly_data = load(weekly_data)
        actual_week_id = "week" + str(get_actual_week())
        actual_weekly_data[actual_week_id][task_to_show]["is done"] = True
        weekly_data.seek(0)
        dump(actual_weekly_data, weekly_data, indent=4, ensure_ascii=False)
        weekly_data.truncate()