import sys
from os import path

# --------------------------------------------------------------------------------
# ------------------------ APP CONFIGURATION -------------------------------------
# --------------------------------------------------------------------------------

# Detect whether the app is running from a PyInstaller bundle.
IS_FROZEN = bool(getattr(sys, "frozen", False))

# Source directory during development.
APP_ACTUAL_DIRECTORY = path.dirname(path.abspath(__file__))

# Read-only resources (fonts and other bundled assets) live inside the PyInstaller
# extraction directory when frozen, and next to the source code in development.
if IS_FROZEN:
    RESOURCE_DIRECTORY = getattr(sys, "_MEIPASS", path.dirname(sys.executable))
    DATA_DIRECTORY = path.join(path.dirname(sys.executable), "data")
else:
    RESOURCE_DIRECTORY = APP_ACTUAL_DIRECTORY
    DATA_DIRECTORY = path.join(APP_ACTUAL_DIRECTORY, "data")

# Define the general data file path
GENERAL_DATA_PATH = path.join(DATA_DIRECTORY, "data.json")

# Define the weekly data file path
WEEKLY_DATA_PATH = path.join(DATA_DIRECTORY, "weekly_data.json")

# Define the font path (read-only resource)
FONT_PATH = path.join(RESOURCE_DIRECTORY, "fonts", "HammersmithOne-Regular.ttf")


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
