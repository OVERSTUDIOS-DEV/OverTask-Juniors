from os import path

# --------------------------------------------------------------------------------
# ------------------------ APP CONFIGURATION -------------------------------------
# --------------------------------------------------------------------------------

# Define the actual directory of the application
APP_ACTUAL_DIRECTORY = path.dirname(path.abspath(__file__))

# Define the data directory path
DATA_DIRECTORY = path.join(APP_ACTUAL_DIRECTORY, "data")

# Define the general data file path
GENERAL_DATA_PATH = path.join(APP_ACTUAL_DIRECTORY, "data", "data.json")

# Define the weekly data file path
WEEKLY_DATA_PATH = path.join(APP_ACTUAL_DIRECTORY, "data", "weekly_data.json") 

# Define the font path
FONT_PATH = path.join(APP_ACTUAL_DIRECTORY, "fonts", "HammersmithOne-Regular.ttf")


# --------------------------------------------------------------------------------
# ------------------------ DEFAULT DATA ------------------------------------------
# --------------------------------------------------------------------------------

# Default data for the application
DEFAULT_GENERAL_DATA = {"username": "USER",
                         "startdate": "",
                         "theme": "ocean",
                         "total_task_recorded": 0,
                         "total_task_completed": 0,
                         "total_task_incomplete": 0,
                         "average_grade": None}

DEFAULT_WEEKLY_DATA = {"week1": {}}

# Default tabs for the application
DEFAULT_TABS = {"credits": {},
                "main menu": {
                    "add new task": {
                        "add new task panel" : [],
                        "add new task viewer" : []},
                    "show weeks": {},
                    "show info": {}
                }}
