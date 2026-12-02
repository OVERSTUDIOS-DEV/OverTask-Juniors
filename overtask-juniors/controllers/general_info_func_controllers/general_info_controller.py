from .general_info_viewer_controller import GeneralInfoViewerController
from helpers import get_number_of_days_since_the_first_execution, get_actual_username, get_total_tasks_recorded,get_general_average_grade_of_all_weeks

# Defining GeneralInfoController class
class GeneralInfoController:
    
    # Configuration of GeneralInfoController class
    def __init__(self, viewer_frame, fonts):
        self.viewer_frame = viewer_frame
        self.fonts = fonts
        self.viewer_controller = GeneralInfoViewerController(self.viewer_frame)

    # This function updates the general info data of the app
    def update_general_info_data(self):
        self.username = get_actual_username()
        self.days_since_joined = get_number_of_days_since_the_first_execution()
        self.total_tasks_recorded = get_total_tasks_recorded()
        self.general_average_grade = get_general_average_grade_of_all_weeks()
    
    # This function shows the general information of teh app into the main viewer
    def show_general_information_viewer(self):
        self.update_general_info_data()
        self.viewer_controller.clean_up_viewer_frame()
        self.viewer_controller.show_general_info_title()
        self.viewer_controller.show_app_general_information(username=self.username,
                                                            total_days_since_joined=self.days_since_joined,
                                                            total_tasks_recorded=self.total_tasks_recorded,
                                                            general_average_grade=self.general_average_grade)
