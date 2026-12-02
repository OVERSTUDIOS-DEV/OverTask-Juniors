from datetime import datetime
from config import DEFAULT_GENERAL_DATA, FONT_PATH, GENERAL_DATA_PATH, WEEKLY_DATA_PATH
from customtkinter import FontManager, CTkFont
from json import load
from math import ceil

#--------------------------------------------------------------------------------
# ------------------------ DATE OR TIME HELPER FUNCTIONS ------------------------
#--------------------------------------------------------------------------------

# Get the current day, month, year, and date in the format "YYYY-MM-DD"
def get_current_day():
    return datetime.now().strftime("%d")

def get_current_month():
    return datetime.now().strftime("%m")

def get_current_year():
    return datetime.now().strftime("%Y")

def get_current_date() -> str:
    return datetime.now().strftime("%Y-%m-%d")


#--------------------------------------------------------------------------------
# ------------------------ TASK HELPER FUNCTIONS --------------------------------
#--------------------------------------------------------------------------------

# Get the total number of tasks recorded in the app
def get_total_tasks_recorded() -> int:
    with open(GENERAL_DATA_PATH, "r", encoding="utf-8") as general_data:
        total_tasks_recorded = load(general_data)["total_task_recorded"]
        return total_tasks_recorded

# Get the number of days since the first execution of the app
def get_number_of_days_since_the_first_execution() -> int:
    with open(GENERAL_DATA_PATH, "r", encoding="utf-8") as general_data:
        start_date_str = load(general_data)["startdate"]
        actual_date_str = get_current_date()
        start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
        actual_date = datetime.strptime(actual_date_str, "%Y-%m-%d")
        days_passed = (actual_date - start_date).days
        return days_passed

# Classify tasks that are completed and not completed
def classify_tasks_that_are_not_completed(all_tasks: dict) -> dict:
    not_completed_tasks = {key : value for key, value in all_tasks.items() if not value["is done"]}
    return not_completed_tasks

def classify_tasks_that_are_completed(all_tasks: dict) -> dict:
    completed_tasks = {key : value for key, value in all_tasks.items() if value["is done"]}
    return completed_tasks


#-----------------------------------------------------------------------------
# ------------------------ WEEK DATA HELPER FUNCTIONS ------------------------
#-----------------------------------------------------------------------------

# Get all weeks of the app
def get_all_weeks_of_the_app() -> dict:
    with open(WEEKLY_DATA_PATH, "r", encoding="utf-8") as weekly_data:
        all_weeks = load(weekly_data)
        return all_weeks

# Get the actual week of the app based on the number of days passed since the first execution
def get_actual_week() -> int:
    total_days_passed = get_number_of_days_since_the_first_execution()
    if total_days_passed == 0:
        actual_week = 1
    else:
        actual_week = ceil(total_days_passed / 7)
    return actual_week

# Get all tasks of a specific week
def get_all_task_of_a_specific_week(week_id : str) -> dict:
    with open(WEEKLY_DATA_PATH, "r", encoding="utf-8") as weekly_data:
        all_task_of_specific_week =  load(weekly_data)[week_id]
        return all_task_of_specific_week

# Get all tasks of the actual week
def get_all_task_of_actual_week() -> dict:
    actual_week = get_actual_week()
    with open(WEEKLY_DATA_PATH, "r", encoding="utf-8") as actual_weekly_data:
        all_task_of_actual_week =  load(actual_weekly_data)[f"week{actual_week}"]
        return all_task_of_actual_week

# Get a specific task of the actual week based on its task ID. Example: task_id = "task1", "task2", "task3", etc.
def get_specific_task_of_the_week(task_id):
    all_task_of_actual_week = get_all_task_of_actual_week()
    return all_task_of_actual_week[task_id]

# Get the total quantity of tasks of the actual week
def get_total_quantity_of_task_of_actual_week():
    all_tasks = get_all_task_of_actual_week()
    return len(all_tasks)

# Get the total quantity of tasks of a specific week based on its week ID. Example: week_id = "week1", "week2", "week3", etc.
def get_total_quantity_of_task_of_a_specific_week(week_id : str) -> int:
    all_tasks = get_all_task_of_a_specific_week(week_id)
    return len(all_tasks)

# Get the total quantity of completed tasks of a specific week based on its week ID. Example: week_id = "week1", "week2", "week3", etc.
def get_total_quantity_of_completed_tasks_of_a_specific_week(week_id : str) -> int:
    all_tasks_completed = classify_tasks_that_are_completed(get_all_task_of_a_specific_week(week_id))
    return len(all_tasks_completed)

# Get the total quantity of not completed tasks of a specific week based on its week ID. Example: week_id = "week1", "week2", "week3", etc.
def get_total_quantity_of_not_completed_tasks_of_a_specific_week(week_id : str) -> int:
    all_tasks_are_not_completed = classify_tasks_that_are_not_completed(get_all_task_of_a_specific_week(week_id))
    return len(all_tasks_are_not_completed)

# Get the total qualification of a specific week based on its week ID. Example: week_id = "week1", "week2", "week3", etc.
def get_total_qualification_of_a_specific_week(week_id : str) -> int:
    try:
        #total_quantitative_score = f"{round(20 * (get_total_quantity_of_completed_tasks_of_a_specific_week(week_id) / get_total_quantity_of_task_of_a_specific_week(week_id)), 2)}"
        total_quantitative_score = f"{get_total_quantity_of_completed_tasks_of_a_specific_week(week_id)} / {get_total_quantity_of_task_of_a_specific_week(week_id)}"
        qualitative_overall_rating = get_total_quantity_of_completed_tasks_of_a_specific_week(week_id) / get_total_quantity_of_task_of_a_specific_week(week_id) 
        if (get_total_quantity_of_completed_tasks_of_a_specific_week(week_id) / get_total_quantity_of_task_of_a_specific_week(week_id)) >= 0.9:
            qualitative_overall_rating = "AD"
        elif (get_total_quantity_of_completed_tasks_of_a_specific_week(week_id) / get_total_quantity_of_task_of_a_specific_week(week_id)) >= 0.7:
            qualitative_overall_rating = "A"
        elif (get_total_quantity_of_completed_tasks_of_a_specific_week(week_id) / get_total_quantity_of_task_of_a_specific_week(week_id)) >= 0.5:
            qualitative_overall_rating = "B"
        else:
            qualitative_overall_rating = "C"
    except ZeroDivisionError:
        total_quantitative_score = "--/--"
        qualitative_overall_rating = "There are not task"
    total_qualification = {
        "total_quantitative_score" : total_quantitative_score,
        "qualitative_overall_rating" : qualitative_overall_rating}
    return total_qualification

# Get the general average grade of all weeks of the app
def get_general_average_grade_of_all_weeks() -> int:
    all_weeks = get_all_weeks_of_the_app()
    total_quantity_of_completed_tasks = 0
    total_quantity_of_tasks = 0
    for week_id in all_weeks.keys():
        total_quantity_of_completed_tasks += get_total_quantity_of_completed_tasks_of_a_specific_week(week_id)
        total_quantity_of_tasks += get_total_quantity_of_task_of_a_specific_week(week_id)
    try:
        general_average_grade = round(20 * (total_quantity_of_completed_tasks / total_quantity_of_tasks), 2)
    except ZeroDivisionError:
        general_average_grade = 0
    return general_average_grade

# Get the total quantity of weeks of the app
def get_total_quantity_of_weeks() -> int:
    with open(WEEKLY_DATA_PATH, "r", encoding="utf-8") as weekly_data:
        all_weeks = load(weekly_data)
        return len(all_weeks)
    
# Get all information of a specific week based on its week ID. Example: week_id = "week1", "week2", "week3", etc.
def get_all_info_of_specific_week(week_id : str) -> dict:
    total_quantity_of_tasks = get_total_quantity_of_task_of_a_specific_week(week_id)
    total_quantity_of_completed_tasks = get_total_quantity_of_completed_tasks_of_a_specific_week(week_id)
    total_quantity_of_not_completed_tasks = get_total_quantity_of_not_completed_tasks_of_a_specific_week(week_id)
    total_qualification = get_total_qualification_of_a_specific_week(week_id)
    week_info = {"total_quantity_of_tasks" : total_quantity_of_tasks,
                 "total_quantity_of_completed_tasks" : total_quantity_of_completed_tasks,
                 "total_quantity_of_not_completed_tasks" : total_quantity_of_not_completed_tasks,
                 "total_qualification" : total_qualification}
    return week_info


# -----------------------------------------------------------------------
# ------------------------ DATA HELPER FUNCTIONS ------------------------
# -----------------------------------------------------------------------

# Generate the default general data of the app
def generate_default_general_data() -> dict:
    data = DEFAULT_GENERAL_DATA.copy()
    data["startdate"] = get_current_date()
    return data

# Get the actual username of the app
def get_actual_username() -> str:
    with open(GENERAL_DATA_PATH, "r", encoding="utf-8") as general_data:
        username = load(general_data)["username"]
        return username
    

# -----------------------------------------------------------------------
# ------------------------ FONT HELPER FUNCTIONS ------------------------
# -----------------------------------------------------------------------

# Get a list of font sizes to use in the app
def get_list_of_font_sizes() -> dict:
    FontManager.load_font(FONT_PATH)
    
    font_size_64 = CTkFont(family="Hammersmith One", size=64)
    font_size_40 = CTkFont(family="Hammersmith One", size=40)
    font_size_20 = CTkFont(family="Hammersmith One", size=20)
    font_size_14 = CTkFont(family="Hammersmith One", size=14)
    
    list_of_font_sizes = {"font_size_64": font_size_64,
                          "font_size_40": font_size_40,
                          "font_size_20": font_size_20,
                          "font_size_14": font_size_14}
    
    return list_of_font_sizes

