from customtkinter import CTkToplevel, CTkLabel, CTkButton, CTkFrame, CTkTextbox
from helpers import get_list_of_font_sizes, get_specific_task_of_the_week
from controllers.app_controllers.app_state_controller import app_state_controller
from controllers.data_controllers.weekly_data_controller import complete_a_task_and_update_weekly_data

# AddNewTaskInfoPanelController class manages the state of the Add New Task Info Panel.
class AddNewTaskInfoPanelController:
    def __init__(self):
        self.number_of_panels = 0
    
add_new_task_info_panel_controller = AddNewTaskInfoPanelController()

# AddNewTaskInfoPanel class represents the panel that displays detailed information about a specific task.
class AddNewTaskInfoPanel(CTkToplevel):
    
    # Configure the Add New Task Info Panel with the specified task to show.
    def __init__(self, task_to_show : str):
        super().__init__(fg_color="#223D4D")

        self.task_to_show_id = task_to_show
        self.task_to_show = get_specific_task_of_the_week(task_to_show)
        self.fonts = get_list_of_font_sizes()
            
        self.title("Task Info")
        self.geometry("525x500")
        self.resizable(0,0)
        self.focus_force()
        self.protocol("WM_DELETE_WINDOW", self.protocol_function)

        # Create the main frame of the add new task panel
        self.put_add_new_task_info_panel_main_frame()
        self.put_add_new_task_info_panel_info_frame()
        self.put_all_info_of_the_task()
    
    
    # ----------------------------------------------------------------------------------
    # ------------------- Add New Task Info Panel Main Frame Widgets -------------------
    # ----------------------------------------------------------------------------------
    
    # Add New Task Info Panel Main Frame Configuration
    def put_add_new_task_info_panel_main_frame(self):
        self.add_new_task_panel_main_frame = CTkFrame(self,
                                                width=475,
                                                height=450,
                                                corner_radius=20,
                                                fg_color="#3D5B6C")
        self.add_new_task_panel_main_frame.place(x=25, y=25)
        
    # Put Add New Task Info Panel Info Frame Configuration
    def put_add_new_task_info_panel_info_frame(self):
        self.add_new_task_info_panel_info_frame = CTkFrame(self.add_new_task_panel_main_frame,
                                                    width=425,
                                                    height=314,
                                                    corner_radius=20,
                                                    fg_color="#1A2E3A")
        self.add_new_task_info_panel_info_frame.place(x=25, y=111)
        
    # Put All Info of the Task
    def put_all_info_of_the_task(self):
        task_title = CTkLabel(master=self.add_new_task_panel_main_frame,
                              text=(self.task_to_show["title"]).upper(),
                              font=self.fonts["font_size_40"])
        
        task_title.place(relx=0.5, y=50, anchor="center")
        
        task_details_title = CTkLabel(master=self.add_new_task_info_panel_info_frame,
                                        text="DETAILS",
                                        font=self.fonts["font_size_20"])
        task_details_title.place(relx=0.5, y=40, anchor="center")
        
        task_details = CTkTextbox(master=self.add_new_task_info_panel_info_frame,      
                                  width=400,
                                  height=80,
                                  font=self.fonts["font_size_14"],
                                  fg_color="#1A2E3A",
                                  border_width=0,
                                  scrollbar_button_color="#3D5B6C",
                                  scrollbar_button_hover_color="#2C495C",)
        
        task_details.insert("0.0", self.task_to_show["details"])
        task_details.configure(state="disabled")
        task_details.place(relx=0.5, y=115, anchor="center")
        
        task_deadline = CTkLabel(master=self.add_new_task_info_panel_info_frame,
                            text=f"DEADLINE: {self.task_to_show['deadline']}",
                            font=self.fonts["font_size_14"])
        task_deadline.place(relx=0.5, y=180, anchor="center")
        
        task_note = CTkLabel(master=self.add_new_task_info_panel_info_frame,
                            text=f"NOTE: {self.task_to_show['note']}",
                            font=self.fonts["font_size_14"])
        task_note.place(relx=0.5, y=220, anchor="center")
        
        complete_task_button = CTkButton(master=self.add_new_task_panel_main_frame,
                                        width=375,
                                        height=40,
                                        text="COMPLETE",
                                        font=self.fonts["font_size_20"],
                                        fg_color="#547D96",
                                        corner_radius=10,
                                        hover_color="#476A80",
                                        bg_color="#1A2E3A",
                                        command=lambda: self.comoplete_task_and_close_the_window())
        
        complete_task_button.place(relx=0.5, y=380, anchor="center")

    
    # ------------------------------------------------------------------------------------------------
    # ----------------------------- Add New Task Info Panel Functionality -----------------------------
    # -------------------------------------------------------------------------------------------------
    
    # Complete the task and close the window, updating the weekly data accordingly.
    def comoplete_task_and_close_the_window(self):
        complete_a_task_and_update_weekly_data(self.task_to_show_id)
        app_state_controller.add_new_task_controller.show_add_new_task_viewer(app_state_controller.task_tab)
        self.protocol_function()
        
    # Protocol function to handle the closing of the panel.
    def protocol_function(self):
        add_new_task_info_panel_controller.number_of_panels -=1
        app_state_controller.add_new_task_controller_parameters_of_open_task_panel["Activater function"]()
        self.destroy()
    
