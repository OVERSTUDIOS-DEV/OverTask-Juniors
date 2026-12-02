from os import path, mkdir
from json import load, dump
from config import GENERAL_DATA_PATH, WEEKLY_DATA_PATH, DATA_DIRECTORY, DEFAULT_WEEKLY_DATA
from helpers import generate_default_general_data, get_actual_week

# Initialize the data and the application
def initialize_the_data():
    try:
        load_data()
        ensure_weekly_data_structure()
        
    except Exception as exeption:
        print(f"Error initializing data: {exeption}")
        return False
    else:
        return True
    
# Load the data from data files (JSON) or create them if they don't exist

def verify_data_files():
    try:
        # Check if the data directory and files exist, if not create them
        if not path.isdir(DATA_DIRECTORY):
            create_data_directory()

        if not path.isfile(GENERAL_DATA_PATH):
            create_general_data_file()

        if not path.isfile(WEEKLY_DATA_PATH):
            create_weekly_data_file()
            
    except Exception as exeption:
        print(f"Error verifying or creating data files: {exeption}")
        return False
    
    else:
        return True
        
def load_data():
    try:
        # Verify the existence of the data files and create them if they don't exist
        if not verify_data_files():
            return False
            
        # Verify if the data files can be loaded correctly
        with open(GENERAL_DATA_PATH, 'r', encoding='utf-8') as general_data_file:
            load(general_data_file)

        with open(WEEKLY_DATA_PATH, 'r', encoding='utf-8') as weekly_data_file:
            load(weekly_data_file)

    except Exception as exeption:
        print(f"Error loading data: {exeption}")
        return False
    
    else:
        return True


# Create the data directory if it doesn't exist
def create_data_directory():
    try:
        mkdir(DATA_DIRECTORY)
        print(f"Data directory created at: {DATA_DIRECTORY}")
    
    except Exception as exeption:
        print(f"Error creating data directory at {DATA_DIRECTORY}: {exeption}")
        
        
# Create the general data file if it doesn't exist
def create_general_data_file():
    try:
        default_general_data = generate_default_general_data()
        with open(GENERAL_DATA_PATH, 'w') as file:
            dump(default_general_data, file, indent=4)
        print(f"Data file created at: {GENERAL_DATA_PATH}")
    
    except Exception as exeption:
        print(f"Error creating data file at {GENERAL_DATA_PATH}: {exeption}")
      
# Create the weekly data file if it doesn't exist
def create_weekly_data_file():
    try:
        with open(WEEKLY_DATA_PATH, 'w') as weekly_file:
            dump(DEFAULT_WEEKLY_DATA, weekly_file, indent=4)
        print(f"Weekly data file created at: {WEEKLY_DATA_PATH}")
    
    except Exception as exeption:
        print(f"Error creating weekly data file at {WEEKLY_DATA_PATH}: {exeption}")


# Ensure that the weekly data structure is correct and contains all necessary weeks
def ensure_weekly_data_structure():
    with open(WEEKLY_DATA_PATH, "r", encoding="utf-8") as weekly_data_file:
        weekly_data = load(weekly_data_file)
        actual_week = get_actual_week()

        for each_week_of_the_actual_week in range(1, actual_week + 1):
            week_number_name = f"week{each_week_of_the_actual_week}"
            
            if week_number_name not in weekly_data:
                weekly_data[week_number_name] = {}
                print(f"Added missing week: {week_number_name}")
        dump(weekly_data, open(WEEKLY_DATA_PATH, "w", encoding="utf-8"), indent=4)