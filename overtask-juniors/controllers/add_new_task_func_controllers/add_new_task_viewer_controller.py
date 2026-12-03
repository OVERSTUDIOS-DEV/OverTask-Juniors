from tkinter import TclError
from customtkinter import CTkLabel, CTkButton
from controllers.app_controllers.viewer_frame_controller import ViewerFrameController
from panels.add_new_task_info_panel import AddNewTaskInfoPanel, add_new_task_info_panel_controller
from controllers.app_controllers.app_state_controller import app_state_controller
from theme import get_color, get_button_style

# Defining add New Task Viewer Controller class 
class AddNewTaskViewerController(ViewerFrameController):
    
    # Defining AddNewTaskViewerController's constructor function 
    def __init__(self, viewer_frame):
        
        # Inherit viewer_frame from ViewerFrameController class
        super().__init__(viewer_frame)
    
    # Show the AddNewTaskViewer's main title into the viewer frame
    def show_add_new_task_viewer_title(self):
        add_new_task_viewer_title = CTkLabel(self.viewer_frame,
                                                text="YOUR TASKS",
                                                font=self.fonts["font_size_40"],
                                                text_color=get_color("text_primary"))
            
        add_new_task_viewer_title.place(relx=0.5, y=50, anchor="center")
    
    # Show all button tasks of the actual week by tabs (each one has 4 tasks) 
    def show_button_tasks_of_the_actual_week(self, all_tasks, all_tabs, tab):
        self.show_add_new_task_viewer_title()
        for cycle, task in enumerate(all_tabs[tab]):
            task_button = CTkButton(
                self.viewer_frame,
                width=435,
                height=60,
                text=all_tasks[task]["title"],
                corner_radius=10,
                font=self.fonts["font_size_20"],
                state="normal",
                **get_button_style("item"),
                command=lambda name=task: self.test_buttons(name))
            task_button.place(x=25, y=(111 + 85 * cycle))

    # This function ensures that the user doesn't create more than 4 task information panels.
    def test_buttons(self, task_id):
        # If a panel is already open for this task, focus it instead of creating a
        # duplicate. This keeps one window per task id and avoids stale references.
        existing_panel = add_new_task_info_panel_controller.get_open_panel(task_id)
        if existing_panel is not None:
            try:
                existing_panel.deiconify()
                existing_panel.lift()
                existing_panel.focus_force()
                return
            except TclError:
                add_new_task_info_panel_controller.unregister_panel(task_id, existing_panel)
                add_new_task_info_panel_controller.number_of_panels = max(
                    0, add_new_task_info_panel_controller.number_of_panels - 1
                )

        if add_new_task_info_panel_controller.number_of_panels < 4:
            new_panel = AddNewTaskInfoPanel(task_id)
            add_new_task_info_panel_controller.register_panel(task_id, new_panel)
            add_new_task_info_panel_controller.number_of_panels += 1
            app_state_controller.add_new_task_controller_parameters_of_open_task_panel["Disactiver function"]()
            