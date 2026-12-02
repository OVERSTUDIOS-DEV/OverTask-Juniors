from config import WEEKLY_DATA_PATH
from json import load, dump
from helpers import get_actual_week, get_current_date
from .general_data_controller import record_new_task

# ------------------------------------------------------------------------------------
# ------------------------ WEEKLY DATA READ / WRITE HELPERS --------------------------
# ------------------------------------------------------------------------------------

# Load the complete weekly data file.
# Every operation works on this in-memory copy and then calls save_weekly_data(),
# so all mutations follow the same read -> modify -> write flow.
def load_weekly_data() -> dict:
    with open(WEEKLY_DATA_PATH, "r", encoding="utf-8") as weekly_data_file:
        return load(weekly_data_file)

# Persist the complete weekly data structure, overwriting the JSON file.
# ensure_ascii=False keeps accented characters and notes readable in the file.
def save_weekly_data(weekly_data : dict):
    with open(WEEKLY_DATA_PATH, "w", encoding="utf-8") as weekly_data_file:
        dump(weekly_data, weekly_data_file, indent=4, ensure_ascii=False)

# Resolve the week that will be modified.
# By default every operation works on the current week, preserving the behaviour of
# the previous functions. A specific week id (for example "week2") can be passed
# later by other views without changing the storage format.
def resolve_week_id(week_id=None) -> str:
    if week_id is None:
        return "week" + str(get_actual_week())
    return week_id

# Generate the next free task id for a week.
# Task ids keep the existing "taskN" format, but the number is based on the highest
# existing suffix instead of len(week) + 1. This avoids overwriting a task after a
# hard delete (for example: task1 and task3 remain, the next id is task4).
def generate_next_task_id(week_tasks : dict) -> str:
    task_numbers = [int(task_id[4:])
                    for task_id in week_tasks
                    if task_id.startswith("task") and task_id[4:].isdigit()]
    next_task_number = max(task_numbers, default=0) + 1
    return f"task{next_task_number}"


# ------------------------------------------------------------------------------------
# ------------------------------ TASK CRUD OPERATIONS --------------------------------
# ------------------------------------------------------------------------------------

# This function stores a new task into the weekly data of the app
def store_new_task(title, details, deadline, note):
    weekly_data = load_weekly_data()
    actual_week_id = resolve_week_id()
    week_tasks = weekly_data.setdefault(actual_week_id, {})
    new_task_id = generate_next_task_id(week_tasks)
    new_task = {"title" : title,
                "details" : details,
                "deadline" : deadline,
                "note" : note,
                "created_date" : get_current_date(),
                "is done" : False}

    week_tasks[new_task_id] = new_task
    save_weekly_data(weekly_data)
    record_new_task()
    return new_task_id

# This function updates the editable information of an existing task.
# Only title, details, deadline and note are replaced.
# created_date and "is done" are intentionally preserved:
# - created_date keeps the historical record of the task.
# - "is done" is the only field used by the weekly score, so editing a task never
#   changes the qualification by itself.
# Returns True when the task was found and saved, False otherwise.
def update_task(task_id, title, details, deadline, note, week_id=None):
    weekly_data = load_weekly_data()
    actual_week_id = resolve_week_id(week_id)
    task_to_update = weekly_data.get(actual_week_id, {}).get(task_id)

    if task_to_update is None:
        return False

    task_to_update["title"] = title
    task_to_update["details"] = details
    task_to_update["deadline"] = deadline
    task_to_update["note"] = note
    save_weekly_data(weekly_data)
    return True

# This function permanently deletes a task from a week (hard delete).
# The remaining task ids are not renumbered, so open references stay valid and
# generate_next_task_id() will still avoid collisions.
# The weekly score does not need to be recalculated manually: helpers.py counts the
# remaining completed/total tasks on every read, so deleting a task updates the
# qualification naturally. Deleting a completed task therefore removes it from both
# the numerator and the denominator of the weekly score.
# Returns True when the task existed and was deleted, False otherwise.
def delete_task(task_id, week_id=None):
    weekly_data = load_weekly_data()
    actual_week_id = resolve_week_id(week_id)
    week_tasks = weekly_data.get(actual_week_id, {})

    if task_id not in week_tasks:
        return False

    del week_tasks[task_id]
    save_weekly_data(weekly_data)
    return True

# This function updates the parameter "is done" of a task when it's completed 
def complete_a_task_and_update_weekly_data(task_to_show):
    weekly_data = load_weekly_data()
    actual_week_id = resolve_week_id()
    weekly_data[actual_week_id][task_to_show]["is done"] = True
    save_weekly_data(weekly_data)
