from customtkinter import CTkToplevel, CTkLabel, CTkButton, CTkFrame, CTkEntry, CTkOptionMenu
from helpers import get_list_of_font_sizes
from controllers.app_controllers.app_state_controller import app_state_controller
from theme import get_color, get_available_themes, get_theme_name

# GeneralInfoSettingsPanelController keeps a single settings window open.
class GeneralInfoSettingsPanelController:
    def __init__(self):
        self.open_panel = None

    # Return the current settings panel if it still exists.
    def get_open_panel(self):
        if self.open_panel is None:
            return None

        try:
            if self.open_panel.winfo_exists():
                return self.open_panel
        except Exception:
            pass

        self.open_panel = None
        return None

    def register_panel(self, panel):
        self.open_panel = panel

    def unregister_panel(self, panel):
        if self.open_panel is panel:
            self.open_panel = None

general_info_settings_panel_controller = GeneralInfoSettingsPanelController()


# GeneralInfoSettingsPanel allows editing the username and selecting the app theme.
class GeneralInfoSettingsPanel(CTkToplevel):
    def __init__(self, username, theme_name, save_function):
        super().__init__(fg_color=get_color("window_bg"))

        self.save_function = save_function
        self.fonts = get_list_of_font_sizes()
        self.is_closed = False

        # Map the visible theme labels used by the option menu back to their ids.
        self.available_themes = get_available_themes()
        self.theme_labels = {label : theme_id for theme_id, label in self.available_themes.items()}

        # The settings modal owns the app tab while it is open. The key controller
        # therefore ignores Enter here instead of reopening or re-triggering General Info.
        app_state_controller.change_app_tab("general_info_settings_panel")

        self.title("Profile & Theme")
        self.geometry("475x450")
        self.resizable(0, 0)
        self.focus_force()
        self.protocol("WM_DELETE_WINDOW", self.close_panel)

        self.put_settings_panel_main_frame()
        self.put_settings_panel_widgets(username, theme_name)

    # -------------------------------------------------------------------------
    # ------------------------- SETTINGS PANEL WIDGETS -------------------------
    # -------------------------------------------------------------------------

    def put_settings_panel_main_frame(self):
        self.settings_panel_main_frame = CTkFrame(self,
                                                  width=425,
                                                  height=400,
                                                  corner_radius=20,
                                                  fg_color=get_color("frame_bg"))
        self.settings_panel_main_frame.place(x=25, y=25)

    def put_settings_panel_widgets(self, username, theme_name):
        title = CTkLabel(self.settings_panel_main_frame,
                         text="SETTINGS",
                         font=self.fonts["font_size_40"],
                         text_color=get_color("text_primary"))
        title.place(relx=0.5, y=55, anchor="center")

        username_label = CTkLabel(self.settings_panel_main_frame,
                                  text="USERNAME",
                                  font=self.fonts["font_size_20"],
                                  text_color=get_color("text_primary"))
        username_label.place(relx=0.5, y=115, anchor="center")

        self.username_entry = CTkEntry(self.settings_panel_main_frame,
                                       width=375,
                                       height=40,
                                       font=self.fonts["font_size_14"],
                                       border_width=0,
                                       fg_color=get_color("input_bg"),
                                       text_color=get_color("text_primary"))
        self.username_entry.insert(0, username)
        self.username_entry.place(relx=0.5, y=155, anchor="center")

        theme_label = CTkLabel(self.settings_panel_main_frame,
                               text="THEME",
                               font=self.fonts["font_size_20"],
                               text_color=get_color("text_primary"))
        theme_label.place(relx=0.5, y=215, anchor="center")

        current_theme_label = self.available_themes.get(theme_name, self.available_themes["ocean"])
        self.theme_option = CTkOptionMenu(self.settings_panel_main_frame,
                                          values=list(self.available_themes.values()),
                                          width=375,
                                          height=40,
                                          font=self.fonts["font_size_14"],
                                          dropdown_font=self.fonts["font_size_14"],
                                          fg_color=get_color("input_bg"),
                                          button_color=get_color("surface"),
                                          text_color=get_color("text_primary"),
                                          dropdown_fg_color=get_color("input_bg"),
                                          dropdown_text_color=get_color("text_primary"),
                                          dropdown_hover_color=get_color("dropdown_hover"),
                                          button_hover_color=get_color("option_menu_hover"))
        self.theme_option.set(current_theme_label)
        self.theme_option.place(relx=0.5, y=255, anchor="center")

        self.error_label = CTkLabel(self.settings_panel_main_frame,
                                    text="",
                                    font=self.fonts["font_size_14"],
                                    text_color=get_color("text_primary"))
        self.error_label.place(relx=0.5, y=300, anchor="center")

        save_button = CTkButton(self.settings_panel_main_frame,
                                width=175,
                                height=40,
                                text="SAVE",
                                font=self.fonts["font_size_14"],
                                text_color=get_color("text_primary"),
                                fg_color=get_color("complete"),
                                hover_color=get_color("complete_hover"),
                                border_width=get_color("border_width"),
                                border_color=get_color("green_border"),
                                corner_radius=10,
                                command=self.save_settings)
        save_button.place(relx=0.5, x=-95, y=350, anchor="center")

        cancel_button = CTkButton(self.settings_panel_main_frame,
                                  width=175,
                                  height=40,
                                  text="CANCEL",
                                  font=self.fonts["font_size_14"],
                                  text_color=get_color("text_primary"),
                                  fg_color=get_color("edit"),
                                  hover_color=get_color("edit_hover"),
                                  border_width=get_color("border_width"),
                                 border_color=get_color("red_border"),
                                  corner_radius=10,
                                  command=self.close_panel)
        cancel_button.place(relx=0.5, x=95, y=350, anchor="center")

    # -------------------------------------------------------------------------
    # --------------------------- PANEL FUNCTIONALITY -------------------------
    # -------------------------------------------------------------------------

    # Validate and persist through GeneralInfoController. If the theme changed, close
    # this modal first and rebuild the interface after a short delay so the destroyed
    # panel is not part of the rebuild.
    def save_settings(self):
        username = self.username_entry.get().strip()
        theme_name = self.theme_labels.get(self.theme_option.get(), get_theme_name())
        success, error_message, theme_changed = self.save_function(username, theme_name)

        if not success:
            self.error_label.configure(text=error_message)
            return

        main_window = self.master
        self.close_panel()

        if theme_changed:
            main_window.after(50, lambda: app_state_controller.reload_interface(show_general_info=True))
        else:
            app_state_controller.general_info_controller.show_general_information_viewer()

    # Idempotent close: unregister the singleton and restore the General Info tab.
    def close_panel(self):
        if self.is_closed:
            return

        self.is_closed = True
        general_info_settings_panel_controller.unregister_panel(self)
        app_state_controller.change_app_tab("show_info_panel")
        self.destroy()
