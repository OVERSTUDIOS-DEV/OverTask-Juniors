from itertools import batched
from .week_viewer_controller import WeekViewerController
from helpers import get_all_weeks_of_the_app

# Defining WeekController class
class WeekController:
    
    # Configurate WeekController class
    def __init__(self, viewer_frame, fonts):
        self.viewer_frame = viewer_frame
        self.fonts = fonts
        self.viewer_controller =  WeekViewerController(self.viewer_frame)
    
    # This function loads all the weeks of the app and all the tabs per moth (weeks)
    def load_weeks_and_tabs(self):
        self.all_weeks_of_the_app = get_all_weeks_of_the_app()
        self.all_tabs_per_month = self.classify_and_return_weeks_of_the_app_by_tabs()
    
    # This function shows the week viewer into the main viewer
    def show_week_viewer(self, tab_to_show : int):
        self.load_weeks_and_tabs()
        self.viewer_controller.clean_up_viewer_frame()
        self.viewer_controller.show_week_viewer_title()
        self.viewer_controller.show_button_weeks_of_the_app(self.all_tabs_per_month, tab_to_show)
        print(f"show_week_viewer called with tab_to_show: {tab_to_show}")
    
    # This function classificates and retuns all the weeks of the app by tabs (each one has 4 weeks)
    def classify_and_return_weeks_of_the_app_by_tabs(self):
        tabs = {}
        if len(self.all_weeks_of_the_app) == 0:
            tabs["tab1"] = []
            return tabs
        else:
            for index, block in enumerate(batched(self.all_weeks_of_the_app, 4)):
                tabs[f"tab{index+1}"] = block    
            return tabs
    
    