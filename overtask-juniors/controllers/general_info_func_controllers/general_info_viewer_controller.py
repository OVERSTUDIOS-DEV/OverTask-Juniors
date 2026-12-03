from customtkinter import CTkLabel, CTkButton
from controllers.app_controllers.viewer_frame_controller import ViewerFrameController
from theme import get_color

# Defining GeneralInfoViewerController class
class GeneralInfoViewerController(ViewerFrameController):
    
    # Configurate GeneralInfoViewerController class (inherits from ViewerFrameController)
    def __init__(self, viewer_frame):
        super().__init__(viewer_frame)
        self.viewer_frame = viewer_frame

    # This function shows the main title of ViewerFrameController into the viewer frame
    def show_general_info_title(self):
        general_info_title = CTkLabel(self.viewer_frame,
                                                text="GENERAL INFO",
                                                font=self.fonts["font_size_40"],
                                                text_color=get_color("text_primary"))
            
        general_info_title.place(relx=0.5, y=50, anchor="center")
    
    # This function shows the general information of the app into the viewer frame.
    # open_settings_function is called by the EDIT button in the username row and by
    # the keyboard shortcut handled in key_press_controller.
    def show_app_general_information(self, username, total_days_since_joined, total_tasks_recorded, general_average_grade, open_settings_function):
        self.username_frame = CTkLabel(self.viewer_frame,
                                       width=435,
                                       height=60,
                                       fg_color=get_color("surface"),
                                       corner_radius=10,
                                       text=None)
        self.username_frame.place(x=25, y=111)
        
        self.total_days_since_joined_frame = CTkLabel(self.viewer_frame,
                                                      width=435,
                                                      height=60,
                                                      fg_color=get_color("surface"),
                                                      corner_radius=10,
                                                      text=None)
        self.total_days_since_joined_frame.place(x=25, y=196)
        
        self.total_tasks_recorded_frame = CTkLabel(self.viewer_frame,
                                                   width=435,
                                                   height=60,
                                                   fg_color=get_color("surface"),
                                                   corner_radius=10,
                                                   text=None)
        self.total_tasks_recorded_frame.place(x=25, y=281)
        
        self.general_average_grade_frame = CTkLabel(self.viewer_frame,
                                                    width=435,
                                                    height=60,
                                                    fg_color=get_color("surface"),
                                                    corner_radius=10,
                                                    text=None)
        self.general_average_grade_frame.place(x=25, y=366)
        
                                               
        self.username_label = CTkLabel(self.username_frame,
                                                text=f"USER: {username}",
                                                font=self.fonts["font_size_20"],
                                                text_color=get_color("text_primary"))
        self.username_label.place(x=15, rely=0.5, anchor="w")

        # Small settings access inside the username row; Enter has the same action.
        self.edit_settings_button = CTkButton(self.username_frame,
                                              width=70,
                                              height=32,
                                              text="EDIT",
                                              font=self.fonts["font_size_14"],
                                              text_color=get_color("text_primary"),
                                              fg_color=get_color("edit_settings"),
                                              hover_color=get_color("edit_settings_hover"),
                                              border_width=get_color("border_width"),
                                              border_color=get_color("yellow_border"),
                                              corner_radius=8,
                                              command=open_settings_function)
        self.edit_settings_button.place(relx=1.0, x=-12, rely=0.5, anchor="e")
        
        
        self.total_days_since_joined_label = CTkLabel(self.total_days_since_joined_frame,
                                                    text=f"TOTAL DAYS: {total_days_since_joined}",
                                                    font=self.fonts["font_size_20"],
                                                    text_color=get_color("text_primary"))
        self.total_days_since_joined_label.place(x=15, rely=0.5, anchor="w")
        
        self.total_tasks_recorded_label = CTkLabel(self.total_tasks_recorded_frame,
                                                    text=f"TOTAL TASKS RECORDED: {total_tasks_recorded}",
                                                    font=self.fonts["font_size_20"],
                                                    text_color=get_color("text_primary"))
        
        self.total_tasks_recorded_label.place(x=15, rely=0.5, anchor="w")
        
        self.general_average_grade_label = CTkLabel(self.general_average_grade_frame,
                                            text=f"AVERAGE GRADE: {general_average_grade}",
                                            font=self.fonts["font_size_20"],
                                            text_color=get_color("text_primary"))
        self.general_average_grade_label.place(x=15, rely=0.5, anchor="w")
