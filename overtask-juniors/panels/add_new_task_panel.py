from customtkinter import CTkOptionMenu, CTkToplevel, CTkLabel, CTkButton, CTkFrame, CTkEntry, CTkTextbox
from helpers import get_current_year, get_current_month, get_current_day, get_specific_task_of_the_week
from controllers.app_controllers.app_state_controller import app_state_controller
from theme import get_color

# AddNewTaskPanel class represents the panel that allows users to add or edit a task.
class AddNewTaskPanel(CTkToplevel):
    
    # Configure the panel for creation (task_to_edit=None) or edition (task_to_edit="taskN").
    # In edit mode the fields are preloaded from the existing task and the final action
    # calls update_task_function(task_id, title, details, deadline, note) instead of the
    # creation function. The data layer preserves created_date and "is done".
    def __init__(self, activater_function, updater_function, add_new_task_function, protocol_function, fonts,
                 task_to_edit=None, update_task_function=None):
        super().__init__(fg_color=get_color("window_bg"))
        
        self.activater_function = activater_function
        self.updater_function = updater_function
        self.add_new_task_function = add_new_task_function
        self.update_task_function = update_task_function
        self.pre_protocol_function = protocol_function
        self.fonts = fonts
        
        # Edit mode state. task_to_edit is the id ("taskN") of the task being edited.
        self.task_to_edit_id = task_to_edit
        self.is_editing = task_to_edit is not None
        self.task_to_edit = get_specific_task_of_the_week(task_to_edit) if self.is_editing else None
        
        self.title("Edit task" if self.is_editing else "Add new task")
        self.geometry("475x450")
        self.resizable(0,0)
        self.focus_force()
        self.protocol("WM_DELETE_WINDOW", self.post_protocol_function)

        # Initialize the parameters for the new task or preload the edited task
        self.initialize_new_task_parameters()
        
        # Create the main frame of the add new task panel
        self.put_add_new_task_panel_main_frame()
        
        # Start the creation/edition process
        self.start_process()
        
    # INITIALIZERS 
    
    # Initialize the task fields. In edit mode they are preloaded from weekly_data.json.
    def initialize_new_task_parameters(self):
        if self.is_editing:
            self.task_title = self.task_to_edit["title"]
            self.task_details = self.task_to_edit["details"]
            self.task_deadline = self.task_to_edit["deadline"]
            self.task_note = self.task_to_edit["note"]
        else:
            self.task_title = ""
            self.task_details = ""
            self.task_deadline = ""
            self.task_note = ""

    # Split the stored deadline into day, month and year for the option menus.
    # The app stores deadlines as "DD-MM-YYYY"; "YYYY-MM-DD" is also accepted so an
    # already existing or manually edited task can still be preloaded correctly.
    def get_initial_deadline_parts(self):
        default_parts = (get_current_day(), get_current_month(), get_current_year())
        if not self.is_editing:
            return default_parts

        parts = self.task_deadline.split("-")
        if len(parts) != 3:
            return default_parts

        if len(parts[0]) == 4:
            year, month, day = parts
        else:
            day, month, year = parts

        return day, month, year
    
    # Initialize the add new task main frame
    def put_add_new_task_panel_main_frame(self):
        print("step 2")
        self.add_new_task_panel_main_frame = CTkFrame(self,
                                                width=425,
                                                height=400,
                                                corner_radius=20,
                                                fg_color=get_color("frame_bg"))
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
                                    fg_color=get_color("input_bg"))
        task_title_entry.insert(0, self.task_title)
        task_title_entry.place(relx=0.5, y=90, anchor = "center")
                
        button_submit_title = CTkButton(self.add_new_task_panel_main_frame,
                                          text="OK",
                                          width=375,
                                          height=40,
                                          fg_color=get_color("surface"),
                                          font=self.fonts["font_size_14"],
                                          text_color=get_color("text_primary"),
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
                                    fg_color=get_color("input_bg"))
        task_details_entry.insert("0.0", self.task_details)
        task_details_entry.place(relx=0.5, y=150, anchor = "center")
                
        button_submit_details = CTkButton(self.add_new_task_panel_main_frame,
                                          text="OK",
                                          width=375,
                                          height=40,
                                          fg_color=get_color("surface"),
                                          font=self.fonts["font_size_14"],
                                          text_color=get_color("text_primary"),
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

        # In edit mode use the stored deadline values; in creation mode use today.
        initial_day, initial_month, initial_year = self.get_initial_deadline_parts()
        if initial_day not in days:
            initial_day = current_day
        if initial_month not in months:
            initial_month = current_month
        if not initial_year.isdigit():
            initial_year = current_year
        elif initial_year not in years:
            years.append(initial_year)
            years.sort()
        
        day_opt = CTkOptionMenu(date_selector_frame,
                                        values=days, width=75,
                                        fg_color=get_color("input_bg"),
                                        button_color=get_color("surface"),
                                        button_hover_color=get_color("option_menu_hover"),
                                        font=self.fonts["font_size_14"],
                                        text_color=get_color("text_primary"),
                                        dropdown_font=self.fonts["font_size_14"],
                                        dropdown_fg_color=get_color("input_bg"),
                                        dropdown_hover_color=get_color("dropdown_hover"))
        day_opt.set(initial_day)
        day_opt.pack(side="left", padx=5)
                
                
        month_opt = CTkOptionMenu(date_selector_frame,
                                          values=months, width=75,
                                          fg_color=get_color("input_bg"),
                                          button_color=get_color("surface"),
                                        button_hover_color=get_color("option_menu_hover"),
                                        font=self.fonts["font_size_14"],
                                        text_color=get_color("text_primary"),
                                        dropdown_font=self.fonts["font_size_14"],
                                        dropdown_fg_color=get_color("input_bg"),
                                        dropdown_hover_color=get_color("dropdown_hover"))
        month_opt.set(initial_month)
        month_opt.pack(side="left", padx=5)

        year_opt = CTkOptionMenu(date_selector_frame,
                                         values=years, width=95,
                                         fg_color=get_color("input_bg"),
                                         button_color=get_color("surface"),
                                        button_hover_color=get_color("option_menu_hover"),
                                        font=self.fonts["font_size_14"],
                                        text_color=get_color("text_primary"),
                                        dropdown_font=self.fonts["font_size_14"],
                                        dropdown_fg_color=get_color("input_bg"),
                                        dropdown_hover_color=get_color("dropdown_hover"))
        year_opt.set(initial_year)
        year_opt.pack(side="left", padx=5)
                
        button_submit_deadline = CTkButton(self.add_new_task_panel_main_frame,
                                          text="OK",
                                          width=375,
                                          height=40,
                                          fg_color=get_color("surface"),
                                          font=self.fonts["font_size_14"],
                                          text_color=get_color("text_primary"),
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
                                    fg_color=get_color("input_bg"))
        task_note_entry.insert("0.0", self.task_note)
        task_note_entry.place(relx=0.5, y=150, anchor = "center")
                
        button_submit_note = CTkButton(self.add_new_task_panel_main_frame,
                                          text="OK",
                                          width=375,
                                          height=40,
                                          fg_color=get_color("surface"),
                                          font=self.fonts["font_size_14"],
                                          text_color=get_color("text_primary"),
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
    
    # Finalize the creation or edition process.
    # Creation stores a new task; edition calls update_task_created with the task id
    # so created_date and "is done" are preserved by the data layer.
    def finalize_task_creation(self):
        if self.is_editing:
            self.update_task_function(self.task_to_edit_id,
                                      self.task_title,
                                      self.task_details,
                                      self.task_deadline,
                                      self.task_note)
        else:
            self.add_new_task_function(self.task_title, self.task_details, self.task_deadline, self.task_note)

        self.activater_function()
        # Refresh the viewer again after the modal closes. The controller already
        # refreshes after an update; doing it here also covers the creation flow.
        self.updater_function(app_state_controller.task_tab)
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
        self.updater_function(app_state_controller.task_tab)
        self.destroy()