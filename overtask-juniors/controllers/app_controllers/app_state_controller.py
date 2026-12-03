# Defining AppStateController class
class AppStateController:
    
    # Default values
    app_tab = "Main manu" 
    task_tab = "tab1" #+ task_tab_int
    task_tab_int = 1
    
    week_tab = "tab1" #+ week_tab_int
    week_tab_int = 1
    
    # General Viewer controller functions
    
    active_the_main_menu_buttons = None
    disactive_the_main_menu_buttons = None
    
    # Add new task viewer controller
    add_new_task_controller = None
    add_new_task_controller_parameters_of_open_task_panel = {"Protocol function" : None,
                                                             "Activater function" : None,
                                                             "Disactiver function" : None}
    task_panel_is_active = False
    
    # Week controller
    week_controller = None
    week_controller_parameters_of_open_week_panel = {"Protocol function" : None,
                                                      "Activater function" : None,
                                                      "Disactiver function" : None}
    week_panel_is_active = False
    
    # General info controller
    general_info_controller = None

    # Interface rebuild callback used after a theme change
    reload_interface = None
    
    
    # App tabs controller
    def change_app_tab(self, new_tab):
        self.app_tab = new_tab
        
    def get_actual_app_tab(self):
        return self.app_tab
    
    # Add new task tabs controller
    def change_tab_of_task(self, new_tab):
        self.task_tab = new_tab
    
    def get_actual_tasks_tab(self):
        return self.task_tab

# Global controller 
app_state_controller = AppStateController()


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
