from json import load, dump
from config import GENERAL_DATA_PATH

# This function loads the general data of the app
def load_general_data():
    with open(GENERAL_DATA_PATH, "r", encoding="utf-8") as general_data:
        general_data_loaded = load(general_data)
        return general_data_loaded

# This function records a new task into the general data tasks counter
def record_new_task():
    actual_general_data = load_general_data()
    with open(GENERAL_DATA_PATH, "w", encoding="utf-8") as general_data:
        actual_general_data["total_task_recorded"] += 1
        dump(actual_general_data, general_data, indent=4, ensure_ascii=False)
        
# # This function records a task when it's completed
def record_completed_task():
    actual_general_data = load_general_data()
    with open(GENERAL_DATA_PATH, "w", encoding="utf-8") as general_data:
        actual_general_data["total_task_completed"] += 1
        actual_general_data["total_task_incomplete"] -= 1
        dump(actual_general_data, general_data, indent=4, ensure_ascii=False)