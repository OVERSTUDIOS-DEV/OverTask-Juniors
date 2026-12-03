from json import load, dump
from config import GENERAL_DATA_PATH

# This function loads the general data of the app
def load_general_data():
    with open(GENERAL_DATA_PATH, "r", encoding="utf-8") as general_data:
        general_data_loaded = load(general_data)
        return general_data_loaded

# Persist the complete general data structure.
def save_general_data(general_data : dict):
    with open(GENERAL_DATA_PATH, "w", encoding="utf-8") as general_data_file:
        dump(general_data, general_data_file, indent=4, ensure_ascii=False)

# Update the username shown in General Info. Returns False for invalid values.
def update_username(new_username) -> bool:
    normalized_username = str(new_username).strip()
    if not normalized_username or len(normalized_username) > 24:
        return False

    actual_general_data = load_general_data()
    actual_general_data["username"] = normalized_username
    save_general_data(actual_general_data)
    return True

# Persist the selected theme id. Theme validation lives in theme.py.
def update_theme(theme_name : str) -> bool:
    actual_general_data = load_general_data()
    actual_general_data["theme"] = theme_name
    save_general_data(actual_general_data)
    return True

# This function records a new task into the general data tasks counter
def record_new_task():
    actual_general_data = load_general_data()
    actual_general_data["total_task_recorded"] += 1
    save_general_data(actual_general_data)
        
# # This function records a task when it's completed
def record_completed_task():
    actual_general_data = load_general_data()
    actual_general_data["total_task_completed"] += 1
    actual_general_data["total_task_incomplete"] -= 1
    save_general_data(actual_general_data)
