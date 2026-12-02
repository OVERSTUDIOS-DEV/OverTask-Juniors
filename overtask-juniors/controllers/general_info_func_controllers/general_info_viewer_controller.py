from customtkinter import CTkLabel
from controllers.app_controllers.viewer_frame_controller import ViewerFrameController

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
                                                text_color="#FFFFFF")
            
        general_info_title.place(relx=0.5, y=50, anchor="center")
    
    # This function shows the general information of the app into the viewer frame
    def show_app_general_information(self, username, total_days_since_joined, total_tasks_recorded, general_average_grade):
        self.username_frame = CTkLabel(self.viewer_frame,
                                       width=435,
                                       height=60,
                                       fg_color="#1A2E3A",
                                       corner_radius=10,
                                       text=None)
        self.username_frame.place(x=25, y=111)
        
        self.total_days_since_joined_frame = CTkLabel(self.viewer_frame,
                                                      width=435,
                                                      height=60,
                                                      fg_color="#1A2E3A",
                                                      corner_radius=10,
                                                      text=None)
        self.total_days_since_joined_frame.place(x=25, y=196)
        
        self.total_tasks_recorded_frame = CTkLabel(self.viewer_frame,
                                                   width=435,
                                                   height=60,
                                                   fg_color="#1A2E3A",
                                                   corner_radius=10,
                                                   text=None)
        self.total_tasks_recorded_frame.place(x=25, y=281)
        
        self.general_average_grade_frame = CTkLabel(self.viewer_frame,
                                                    width=435,
                                                    height=60,
                                                    fg_color="#1A2E3A",
                                                    corner_radius=10,
                                                    text=None)
        self.general_average_grade_frame.place(x=25, y=366)
        
                                               
        self.username_label = CTkLabel(self.username_frame,
                                                text=f"USER: {username}",
                                                font=self.fonts["font_size_20"],
                                                text_color="#FFFFFF")
        self.username_label.place(x=15, rely=0.5, anchor="w")
        
        
        self.total_days_since_joined_label = CTkLabel(self.total_days_since_joined_frame,
                                                    text=f"TOTAL DAYS: {total_days_since_joined}",
                                                    font=self.fonts["font_size_20"],
                                                    text_color="#FFFFFF")
        self.total_days_since_joined_label.place(x=15, rely=0.5, anchor="w")
        
        self.total_tasks_recorded_label = CTkLabel(self.total_tasks_recorded_frame,
                                                    text=f"TOTAL TASKS RECORDED: {total_tasks_recorded}",
                                                    font=self.fonts["font_size_20"],
                                                    text_color="#FFFFFF")
        
        self.total_tasks_recorded_label.place(x=15, rely=0.5, anchor="w")
        
        self.general_average_grade_label = CTkLabel(self.general_average_grade_frame,
                                            text=f"AVERAGE GRADE: {general_average_grade}",
                                            font=self.fonts["font_size_20"],
                                            text_color="#FFFFFF")
        self.general_average_grade_label.place(x=15, rely=0.5, anchor="w")
