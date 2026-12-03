from customtkinter import CTkToplevel, CTkLabel, CTkFrame
from helpers import get_list_of_font_sizes, get_all_info_of_specific_week
from theme import get_color

# WeekInfoPanelController class manages the state of the Week Info Panel.
class WeekInfoPanelController:
    def __init__(self):
        self.number_of_panels = 0
week_info_panel_controller = WeekInfoPanelController()


# WeekInfoPanel class represents the panel that displays detailed information about a specific week.
class WeekInfoPanel(CTkToplevel):
    
    # Configure the Week Info Panel with the specified week to show.
    def __init__(self, week_to_show : str):
        super().__init__(fg_color=get_color("window_bg"))
        self.week_to_show = week_to_show
        self.fonts = get_list_of_font_sizes()
            
        self.title("Week Info")
        self.geometry("525x500")
        self.resizable(0,0)
        self.focus_force()
        self.protocol("WM_DELETE_WINDOW", self.protocol_function)

        self.all_week_information = get_all_info_of_specific_week(self.week_to_show)
        
        # Create the main frame of the add new task panel
        self.put_week_info_panel_main_frame()
        self.put_week_info_panel_info_frame()
        self.put_all_info_of_the_week()


    # ----------------------------------------------------------------------------
    # -------------------- Week Info Panel Main Frame Widgets --------------------
    # ----------------------------------------------------------------------------
    
    # Put Week Info Panel Main Frame Configuration
    def put_week_info_panel_main_frame(self):
        self.week_info_panel_main_frame = CTkFrame(self,
                                                width=475,
                                                height=450,
                                                corner_radius=20,
                                                fg_color=get_color("frame_bg"))
        self.week_info_panel_main_frame.place(x=25, y=25)
    
    # Put Week Info Panel Info Frame Configuration
    def put_week_info_panel_info_frame(self):
        self.week_info_panel_info_frame = CTkFrame(self.week_info_panel_main_frame,
                                                    width=425,
                                                    height=314,
                                                    corner_radius=20,
                                                    fg_color=get_color("surface"))
        self.week_info_panel_info_frame.place(x=25, y=111)
    
    # Put All Info of the Week
    def put_all_info_of_the_week(self):
        week_title = CTkLabel(master=self.week_info_panel_main_frame,
                              text=(self.week_to_show).upper().replace("WEEK", "WEEK "),
                              font=self.fonts["font_size_40"])
        
        week_title.place(relx=0.5, y=50, anchor="center")
        
        week_details_title = CTkLabel(master=self.week_info_panel_info_frame,
                                        text="DETAILS",
                                        font=self.fonts["font_size_20"])
        week_details_title.place(relx=0.5, y=40, anchor="center")
        
        week_total_tasks = CTkLabel(master=self.week_info_panel_info_frame,
                                        text=f"TOTAL TASKS: {self.all_week_information["total_quantity_of_tasks"]}",
                                        font=self.fonts["font_size_14"])
        
        week_total_tasks.place(relx=0.5, y=75, anchor="center")
        
        weeK_total_task_completed = CTkLabel(master=self.week_info_panel_info_frame,
                                            text=f"TASKS COMPLETED: {self.all_week_information["total_quantity_of_completed_tasks"]}",
                                            font=self.fonts["font_size_14"])
        
        weeK_total_task_completed.place(relx=0.5, y=110, anchor="center")
        
        week_total_tasks_not_completed = CTkLabel(master=self.week_info_panel_info_frame,
                                            text=f"TASKS NOT COMPLETED: {self.all_week_information["total_quantity_of_not_completed_tasks"]}",
                                            font=self.fonts["font_size_14"])
        
        week_total_tasks_not_completed.place(relx=0.5, y=145, anchor="center")
        
        week_final_qualification = CTkLabel(master=self.week_info_panel_info_frame,
                                            text=f"QUALIFICATION: {self.all_week_information["total_qualification"]["total_quantitative_score"]}",
                                            font=self.fonts["font_size_20"])
        
        week_final_qualification.place(relx=0.5, y=260, anchor="center")
    
    
    # -------------------------------------------------------------------------
    # --------------------- Week Info Panel Functionality ---------------------
    # -------------------------------------------------------------------------
    
    # This function will ativate if the add new task panel is closed
    def protocol_function(self):
        week_info_panel_controller.number_of_panels -= 1
        self.destroy()
        