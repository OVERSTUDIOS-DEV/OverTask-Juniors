from customtkinter import CTkLabel, CTkButton
from controllers.app_controllers.viewer_frame_controller import ViewerFrameController
from panels.week_info_panel import WeekInfoPanel, week_info_panel_controller
from theme import get_color

# Defining WeekViewerController class
class WeekViewerController(ViewerFrameController):
    
    # Configurate WeekViewerController class
    def __init__(self, viewer_frame):
        super().__init__(viewer_frame)
        self.viewer_frame = viewer_frame

    # This function shows the main title of the week viewer into the main viewer frame
    def show_week_viewer_title(self):
        week_viewer_title = CTkLabel(self.viewer_frame,
                                                text="WEEKS",
                                                font=self.fonts["font_size_40"],
                                                text_color=get_color("text_primary"))
            
        week_viewer_title.place(relx=0.5, y=50, anchor="center")
    
    # This function shows all the button weeks of the app into the main viewer frame
    def show_button_weeks_of_the_app(self, all_tabs, tab_to_show):
        self.show_week_viewer_title()

        for cycle, week in enumerate(all_tabs[tab_to_show]):
            week_button = CTkButton(
                self.viewer_frame,
                width=435,
                height=60,
                text=f"{week}".replace("week", "WEEK "),
                fg_color=get_color("surface"),
                corner_radius=10,
                font=self.fonts["font_size_20"],
                text_color=get_color("text_primary"),
                hover_color=get_color("surface_hover"),
                state="normal",
                command=lambda week_id=week: self.test_buttons(week_id))
            
            week_button.place(x=25, y=(111 + 85 * cycle))
    
    # This function ensures that the user doesn't create more than 4 week information panels.
    def test_buttons(self, week_id):
        if week_info_panel_controller.number_of_panels < 4:
            WeekInfoPanel(week_id)
            week_info_panel_controller.number_of_panels += 1
    