from .app_state_controller import app_state_controller
from helpers import get_all_task_of_actual_week, classify_tasks_that_are_not_completed, get_total_quantity_of_weeks
from math import ceil

# Defining KeyPressController class
class KeyPressController():
    
    # Define all the keys that the application will use during execution
    def __init__(self):
        self.all_keys = ["Return", "Escape", "Left", "Right", "F3", "Enter", "KP_Enter"]
        
    # This function filters the key that the user has pressed
    def filter_pressed_key(self, key):
        self.app_tab = app_state_controller.get_actual_app_tab()
        key_pressed = key.keysym
        if key_pressed in self.all_keys:
            self.manage_function(self.app_tab, key_pressed)
    
    
    # -----------------------------------------------------------
    # -------------------- Functions manager --------------------
    # -----------------------------------------------------------
    
    # Depending on the key pressed and the tab in which it was pressed, this function performs an action within the app.
    #TODO: Add more key features to the application; currently, functionality is limited to the "Add new task viewer" view and the "Week viewer" view.
    def manage_function(self, app_tab, key):
        match key:
            case "Return" | "Enter" | "KP_Enter":
                if app_tab == "Add new task viewer":
                    add_new_task_return_key_manager()

                elif app_tab == "show_info_panel" and app_state_controller.general_info_controller is not None:
                    # The settings modal changes app_tab while open, so this branch is
                    # only reached from the General Info viewer, never from the modal.
                    app_state_controller.general_info_controller.open_general_info_settings_panel()
                   
            case "Left":
                if app_tab == "Add new task viewer":
                    add_new_task_left_key_manager()
                
                elif app_tab == "show_week_panel":
                    show_week_left_key_manager()
                    print("left")
            
            case "Right":
                if app_tab == "Add new task viewer":
                    add_new_task_right_key_manager()
                
                elif app_tab == "show_week_panel":
                    show_week_right_key_manager()
                    print("right")
            
# ----------------------------------------------------------------
# -------------------- ADD NEW TASK FUNCTIONS --------------------
# ----------------------------------------------------------------

# This function returns the quantity of tabs of the actual week (tasks)
def add_new_task_get_quantity_of_tabs():
    quantity_of_task = len(classify_tasks_that_are_not_completed(get_all_task_of_actual_week()))
    quantity_of_tabs = ceil(quantity_of_task / 4)
    return quantity_of_tabs

# This function will execute when the user press the right key into "Add new task viewer" tab.
def add_new_task_right_key_manager():
    quantity_of_task = add_new_task_get_quantity_of_tabs()
    if app_state_controller.task_tab_int < quantity_of_task:
        app_state_controller.task_tab_int += 1
    else:
        app_state_controller.task_tab_int += 0
    app_state_controller.task_tab = "tab" + str(app_state_controller.task_tab_int)
    app_state_controller.add_new_task_controller.show_add_new_task_viewer(app_state_controller.task_tab)

# This function will execute when the user press the left key into "Add new task viewer" tab.
def add_new_task_left_key_manager():    
    if app_state_controller.task_tab_int > 1:
        app_state_controller.task_tab_int -= 1
    else:
        app_state_controller.task_tab_int -= 0
    app_state_controller.task_tab = "tab" + str(app_state_controller.task_tab_int)
    app_state_controller.add_new_task_controller.show_add_new_task_viewer(app_state_controller.task_tab)

# This function will execute when the user press the return key into "Add new task viewer" tab.
def add_new_task_return_key_manager():
    if not app_state_controller.task_panel_is_active:
        app_state_controller.add_new_task_controller_parameters_of_open_task_panel["Disactiver function"]()
        app_state_controller.add_new_task_controller.initialize_add_new_task_panel(app_state_controller.add_new_task_controller_parameters_of_open_task_panel["Protocol function"],
                                                                                   app_state_controller.add_new_task_controller_parameters_of_open_task_panel["Activater function"])
        app_state_controller.task_panel_is_active = True
        
        
# ----------------------------------------------------------------
# -------------------- WEEK FUNCTIONS ----------------------------
# ----------------------------------------------------------------

# This function returns the quantity of tabs of the actual week (weeks)
def show_week_get_quantity_of_tabs():
    quantity_of_weeks = get_total_quantity_of_weeks()
    quantity_of_tabs = ceil(quantity_of_weeks / 4)
    return quantity_of_tabs

# This function will execute when the user press the right key into "show_week_panel" tab.
def show_week_right_key_manager():
    quantity_of_weeks = show_week_get_quantity_of_tabs()
    if app_state_controller.week_tab_int < quantity_of_weeks:
        app_state_controller.week_tab_int += 1      
    else:
        app_state_controller.week_tab_int += 0     
    app_state_controller.week_tab = "tab" + str(app_state_controller.week_tab_int)
    app_state_controller.week_controller.show_week_viewer(app_state_controller.week_tab)    

# This function will execute when the user press the left key into "show_week_panel" tab.
def show_week_left_key_manager():
    if app_state_controller.week_tab_int > 1:
        app_state_controller.week_tab_int -= 1
    else:
        app_state_controller.week_tab_int -= 0
    app_state_controller.week_tab = "tab" + str(app_state_controller.week_tab_int)
    app_state_controller.week_controller.show_week_viewer(app_state_controller.week_tab)


# Create key_press_controller as global controller
key_press_controller = KeyPressController()


#TODO: All the tabs:
# CREDITS
# - Credits

# MAIN MENU
# - Main manu
# - Add new task viewer
#   - Put task title panel
#   - Put task details panel
#   - Put task deadline panel
#   - Put task note panel
#   
#   - Task info panel

# - Week viewer
# - Info viewer
