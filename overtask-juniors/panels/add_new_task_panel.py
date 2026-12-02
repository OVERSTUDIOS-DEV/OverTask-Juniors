from customtkinter import CTkOptionMenu, CTkToplevel, CTkLabel, CTkButton, CTkFrame, CTkEntry, CTkTextbox
from helpers import get_current_year, get_current_month, get_current_day
from controllers.app_controllers.app_state_controller import app_state_controller

# AddNewTaskPanel class represents the panel that allows users to add a new task to the application.
class AddNewTaskPanel(CTkToplevel):
    
    # Add New Task Panel Configuration with the specified activater function, updater function, add new task function, protocol function, and fonts.
    def __init__(self, activater_function, updater_function, add_new_task_function, protocol_function, fonts):
        super().__init__(fg_color="#223D4D")
        
        self.activater_function = activater_function
        self.updater_function = updater_function
        self.add_new_task_function = add_new_task_function
        self.pre_protocol_function = protocol_function
        self.fonts = fonts
        
        self.title("Add new task")
        self.geometry("475x450")
        self.resizable(0,0)
        self.focus_force()
        self.protocol("WM_DELETE_WINDOW", self.post_protocol_function)

        # Initialize the parameters for the new task
        self.initialize_new_task_parameters()
        
        # Create the main frame of the add new task panel
        self.put_add_new_task_panel_main_frame()
        
        # Initialize the process of creating a new task
        self.start_process()
        
    # INITIALIZERS 
    
    # Initialize the parameters of the new task
    def initialize_new_task_parameters(self):
        print("step 1")
        self.task_title = ""
        self.task_details = ""
        self.task_deadline = ""
        self.task_note = ""
    
    # Initialize the add new task main frame
    def put_add_new_task_panel_main_frame(self):
        print("step 2")
        self.add_new_task_panel_main_frame = CTkFrame(self,
                                                width=425,
                                                height=400,
                                                corner_radius=20,
                                                fg_color="#3D5B6C")
        self.add_new_task_panel_main_frame.place(x=25, y=25)
    
    # Run the procees of adding new task
    def start_process(self):
        print("step 3")
        self.put_task_title()
            
    
    # ------------------------------------------------------------------------------------------
    # ----------------------------- PROCESS OF CREATING A NEW TASK -----------------------------
    # ------------------------------------------------------------------------------------------
    
    # 1) Task Title (First step)
    def put_task_title(self):
        app_state_controller.change_app_tab("Put task title panel")
        
        
        task_title_text = CTkLabel(self.add_new_task_panel_main_frame,
                                   text="TITLE OF YOUR TASK",
                                   font=self.fonts["font_size_20"])
        task_title_text.place(relx=0.5, y=50, anchor="center")
                            
        task_title_entry = CTkEntry(self.add_new_task_panel_main_frame,
                                    width=375,
                                    height=40,
                                    placeholder_text="Put your tasks title...",
                                    font=self.fonts["font_size_14"],
                                    border_width=0,
                                    fg_color="#223D4D")
        task_title_entry.place(relx=0.5, y=90, anchor = "center")
                
        button_submit_title = CTkButton(self.add_new_task_panel_main_frame,
                                          text="OK",
                                          width=375,
                                          height=40,
                                          fg_color="#1A2E3A",
                                          font=self.fonts["font_size_14"],
                                          hover=0,
                                          command=lambda: self.submit_data_and_continue_process(task_title_entry.get(), "task_title", self.put_task_details))
        button_submit_title.place(relx=0.5, y=350, anchor="center")
    
    # 2) Task Details (Second step)
    def put_task_details(self):
        app_state_controller.change_app_tab("Put task details panel")
        
        
        task_details_text = CTkLabel(self.add_new_task_panel_main_frame,
                                   text="DETAILS OF YOUR TASK",
                                   font=self.fonts["font_size_20"])
        task_details_text.place(relx=0.5, y=50, anchor="center")
                            
        task_details_entry = CTkTextbox(self.add_new_task_panel_main_frame,
                                    width=375,
                                    height=100,
                                    font=self.fonts["font_size_14"],
                                    border_width=0,
                                    fg_color="#223D4D")
        task_details_entry.place(relx=0.5, y=150, anchor = "center")
                
        button_submit_details = CTkButton(self.add_new_task_panel_main_frame,
                                          text="OK",
                                          width=375,
                                          height=40,
                                          fg_color="#1A2E3A",
                                          font=self.fonts["font_size_14"],
                                          hover=0,
                                          command=lambda: self.submit_data_and_continue_process(task_details_entry.get("1.0", "end").strip(), "task_details", self.put_task_deadline))
        button_submit_details.place(relx=0.5, y=350, anchor="center")
    
    # 3) Task Deadline (Third step)
    def put_task_deadline(self):
        app_state_controller.change_app_tab("Put task deadline panel")
        
        
        task_deadline_text = CTkLabel(self.add_new_task_panel_main_frame,
                                   text="DEADLINE OF YOUR TASK",
                                   font=self.fonts["font_size_20"])
        task_deadline_text.place(relx=0.5, y=50, anchor="center")
        
        date_selector_frame = CTkFrame(self.add_new_task_panel_main_frame, fg_color="transparent")
        date_selector_frame.place(relx=0.5, y=120, anchor="center")
        
        current_day = get_current_day()
        days = [f"{i:02d}" for i in range(1, 32)]
        
        current_month = get_current_month()
        months = [f"{i:02d}" for i in range(1, 13)]
        
        current_year = get_current_year()
        years = [str(i) for i in range(int(current_year), int(current_year) + 5)]
        
        day_opt = CTkOptionMenu(date_selector_frame,
                                        values=days, width=75,
                                        fg_color="#223D4D",
                                        button_color="#1A2E3A",
                                        font=self.fonts["font_size_14"],
                                        dropdown_font=self.fonts["font_size_14"],
                                        dropdown_fg_color="#223D4D",
                                        dropdown_hover_color="#3D5B6C")
        day_opt.set(current_day)
        day_opt.pack(side="left", padx=5)
                
                
        month_opt = CTkOptionMenu(date_selector_frame,
                                          values=months, width=75,
                                          fg_color="#223D4D",
                                          button_color="#1A2E3A",
                                        font=self.fonts["font_size_14"],
                                        dropdown_font=self.fonts["font_size_14"],
                                        dropdown_fg_color="#223D4D",
                                        dropdown_hover_color="#3D5B6C")
        month_opt.set(current_month)
        month_opt.pack(side="left", padx=5)

        year_opt = CTkOptionMenu(date_selector_frame,
                                         values=years, width=95,
                                         fg_color="#223D4D",
                                         button_color="#1A2E3A",
                                        font=self.fonts["font_size_14"],
                                        dropdown_font=self.fonts["font_size_14"],
                                        dropdown_fg_color="#223D4D",
                                        dropdown_hover_color="#3D5B6C")
        year_opt.set(current_year)
        year_opt.pack(side="left", padx=5)
                
        button_submit_deadline = CTkButton(self.add_new_task_panel_main_frame,
                                          text="OK",
                                          width=375,
                                          height=40,
                                          fg_color="#1A2E3A",
                                          font=self.fonts["font_size_14"],
                                          hover=0,
                                          command=lambda: self.submit_data_and_continue_process(f"{day_opt.get()}-{month_opt.get()}-{year_opt.get()}", "task_deadline", self.put_task_note))
        button_submit_deadline.place(relx=0.5, y=350, anchor="center")
    
    # 4) Task Note (Last step)
    def put_task_note(self):
        
        app_state_controller.change_app_tab("Put task note panel")
        
        task_note_text = CTkLabel(self.add_new_task_panel_main_frame,
                                   text="NOTE OF YOUR TASK",
                                   font=self.fonts["font_size_20"])
        task_note_text.place(relx=0.5, y=50, anchor="center")
                            
        task_note_entry = CTkTextbox(self.add_new_task_panel_main_frame,
                                    width=375,
                                    height=100,
                                    font=self.fonts["font_size_14"],
                                    border_width=0,
                                    fg_color="#223D4D")
        task_note_entry.place(relx=0.5, y=150, anchor = "center")
                
        button_submit_note = CTkButton(self.add_new_task_panel_main_frame,
                                          text="OK",
                                          width=375,
                                          height=40,
                                          fg_color="#1A2E3A",
                                          font=self.fonts["font_size_14"],
                                          hover=0,
                                          command=lambda: self.submit_data_and_continue_process(task_note_entry.get("1.0", "end").strip(), "task_note", self.finalize_task_creation))
        button_submit_note.place(relx=0.5, y=350, anchor="center")
    
    # Sumbmit each data of the new task. Then, continue the process     
    def submit_data_and_continue_process(self, data, data_type, next_function):
        if data_type == "task_title":
            self.task_title = data
        elif data_type == "task_details":
            self.task_details = data
        elif data_type == "task_deadline":
            self.task_deadline = data
        elif data_type == "task_note":
            self.task_note = data
            
        self.clean_panel()
        next_function()
    
    # Finalize the new task creation process
    def finalize_task_creation(self):
        self.add_new_task_function(self.task_title, self.task_details, self.task_deadline, self.task_note)
        self.activater_function()
        self.updater_function(app_state_controller.task_tab_int)
        app_state_controller.change_app_tab("Add new task viewer")
        app_state_controller.task_panel_is_active = False
        
        self.destroy()

    # Clean all the widgets contained in the add new task main frame
    def clean_panel(self):
        for widget in self.add_new_task_panel_main_frame.winfo_children():
            widget.destroy()
    
    # This function will ativate if the add new task panel is closed
    def post_protocol_function(self):
        self.pre_protocol_function()
        self.updater_function(app_state_controller.task_tab_int)
        self.destroy()