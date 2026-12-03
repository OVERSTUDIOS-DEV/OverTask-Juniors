from .general_info_viewer_controller import GeneralInfoViewerController
from helpers import get_number_of_days_since_the_first_execution, get_actual_username, get_total_tasks_recorded,get_general_average_grade_of_all_weeks
from controllers.data_controllers.general_data_controller import update_username
from panels.general_info_settings_panel import GeneralInfoSettingsPanel, general_info_settings_panel_controller
from theme import get_available_themes, get_theme_name, save_theme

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
                                                            general_average_grade=self.general_average_grade,
                                                            open_settings_function=self.open_general_info_settings_panel)

    # Open the Profile & Theme settings modal. The EDIT button and the Enter shortcut
    # share this method, so only one settings window can exist at a time.
    def open_general_info_settings_panel(self):
        existing_panel = general_info_settings_panel_controller.get_open_panel()
        if existing_panel is not None:
            existing_panel.deiconify()
            existing_panel.lift()
            existing_panel.focus_force()
            return

        settings_panel = GeneralInfoSettingsPanel(get_actual_username(),
                                                  get_theme_name(),
                                                  self.save_profile_settings)
        general_info_settings_panel_controller.register_panel(settings_panel)

    # Validate and persist the profile settings.
    # Returns (success, error_message, theme_changed) for the settings panel.
    def save_profile_settings(self, username, theme_name):
        username = username.strip()

        if not username:
            return False, "Username cannot be empty.", False
        if len(username) > 24:
            return False, "Username must be 24 characters or less.", False
        if theme_name not in get_available_themes():
            return False, "Invalid theme.", False

        username_changed = username != get_actual_username()
        theme_changed = theme_name != get_theme_name()

        if username_changed and not update_username(username):
            return False, "Could not save the username.", False
        if theme_changed and not save_theme(theme_name):
            return False, "Could not save the theme.", False

        return True, "", theme_changed
