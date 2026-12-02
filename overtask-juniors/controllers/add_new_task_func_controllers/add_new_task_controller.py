from .add_new_task_viewer_controller import AddNewTaskViewerController
from helpers import get_all_task_of_actual_week, classify_tasks_that_are_not_completed
from itertools import batched
from panels.add_new_task_panel import AddNewTaskPanel
from controllers.data_controllers.weekly_data_controller import store_new_task, update_task, delete_task
from controllers.app_controllers.app_state_controller import app_state_controller

# Defining Add New Task Controller class
class AddNewTaskController:
    
    # Add New Task Controller configuration
    def __init__(self, viewer_frame, fonts):
        self.fonts = fonts
        self.viewer_frame = viewer_frame
        self.viewer_controller = AddNewTaskViewerController(self.viewer_frame)
        
        # Load task and tabs of the app
        self.load_tasks_and_tabs()
    
    # Initialize the add new task panel
    def initialize_add_new_task_panel(self, protocol_function, activater_function):
        app_state_controller.app_tab = "add_new_task_panel"
        self.add_new_task_panel = AddNewTaskPanel(activater_function ,self.show_add_new_task_viewer, self.store_new_task_created, protocol_function, self.fonts)

    # Open AddNewTaskPanel in edit mode for an existing task.
    # It reuses the modal callbacks stored when the add-new-task flow was opened, so
    # closing the edit panel restores the main menu and the task viewer exactly like
    # the creation panel. Returns False if the callbacks are not available.
    def open_edit_task_panel(self, task_id):
        panel_callbacks = app_state_controller.add_new_task_controller_parameters_of_open_task_panel
        required_callbacks = ("Protocol function", "Activater function", "Disactiver function")

        if not all(callable(panel_callbacks[callback]) for callback in required_callbacks):
            print("Cannot open the edit panel: task panel callbacks are not configured.")
            return False

        app_state_controller.app_tab = "add_new_task_panel"
        app_state_controller.task_panel_is_active = True
        panel_callbacks["Disactiver function"]()

        self.add_new_task_panel = AddNewTaskPanel(panel_callbacks["Activater function"],
                                                  self.show_add_new_task_viewer,
                                                  self.store_new_task_created,
                                                  panel_callbacks["Protocol function"],
                                                  self.fonts,
                                                  task_to_edit=task_id,
                                                  update_task_function=self.update_task_created)
        return True
    
    # Load all the tasks, then clasificate in tabs
    #! This functions also works like data updater 
    def load_tasks_and_tabs(self):
        self.all_tasks_of_the_actual_week_are_not_completed = classify_tasks_that_are_not_completed(get_all_task_of_actual_week())
        self.tabs = self.classify_and_return_tasks_of_the_actual_week_by_tabs()
        
        print(f"Tabs NOW: {self.tabs}")
        print(f"{app_state_controller.task_tab} is the actual tab")
        print(f"{app_state_controller.task_tab_int} is the actual tab int")
     
    # Show the add new task viewer
    #! This functions also works like visualize updater 
    def show_add_new_task_viewer(self, tab_to_show : str):
        self.load_tasks_and_tabs()
        if tab_to_show not in self.tabs:
            tab_to_show = f"tab{len(self.tabs)}"
            app_state_controller.task_tab_int = len(self.tabs)
            app_state_controller.task_tab = tab_to_show
        self.viewer_controller.clean_up_viewer_frame()
        self.viewer_controller.show_add_new_task_viewer_title()
        self.viewer_controller.show_button_tasks_of_the_actual_week(self.all_tasks_of_the_actual_week_are_not_completed, self.tabs, tab_to_show)

    # Classify and return tasks of the actual week by tabs
    def classify_and_return_tasks_of_the_actual_week_by_tabs(self):
            tabs = {}
            if len(self.all_tasks_of_the_actual_week_are_not_completed) == 0:
                tabs["tab1"] = []
                return tabs
            else:
                for index, block in enumerate(batched(self.all_tasks_of_the_actual_week_are_not_completed, 4)):
                    tabs[f"tab{index+1}"] = block    
                return tabs
            
    # Save and store the new task in weekly_data.json
    def store_new_task_created(self, title, details, deadline, note):
        return store_new_task(title, details, deadline, note)

    # Update the editable fields of an existing task and refresh the current view.
    # The data controller preserves created_date and "is done", so editing a task
    # does not modify the weekly score. Returns True when the task was updated.
    def update_task_created(self, task_id, title, details, deadline, note):
        task_was_updated = update_task(task_id, title, details, deadline, note)

        if task_was_updated:
            self.refresh_viewer_after_task_change()

        return task_was_updated

    # Permanently delete an existing task and refresh the current view.
    # The weekly score is recalculated by helpers.py from the remaining tasks, so no
    # score data is stored or recalculated here. Returns True when the task was deleted.
    def delete_task_created(self, task_id):
        task_was_deleted = delete_task(task_id)

        if task_was_deleted:
            self.refresh_viewer_after_task_change()

        return task_was_deleted

    # Reload the tasks from JSON and redraw the viewer after an edit or a delete.
    # show_add_new_task_viewer already handles a tab that no longer exists (for example
    # after deleting the only task of the last tab), falling back to the last valid tab.
    def refresh_viewer_after_task_change(self):
        self.show_add_new_task_viewer(app_state_controller.task_tab)
