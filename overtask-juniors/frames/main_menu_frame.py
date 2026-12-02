from customtkinter import CTkButton, CTkLabel, CTkFrame
from helpers import get_list_of_font_sizes
from controllers.app_controllers.app_state_controller import app_state_controller
from controllers.add_new_task_func_controllers.add_new_task_controller import AddNewTaskController
from controllers.week_func_controllers.week_controller import WeekController
from controllers.general_info_func_controllers.general_info_controller import GeneralInfoController

# MainMenuFrame class represents the main menu screen of the application.
class MainMenuFrame(CTkFrame):
    def __init__(self, master, viewer_frame):
        
        # Initialize the MainMenuFrame with the specified master and viewer_frame.
        super().__init__(master=master, width=250, height=450, fg_color="#3D5B6C", corner_radius=20)
        self.app_fonts = get_list_of_font_sizes()
        self.master = master
        self.viewer_frame = viewer_frame
        
        # Create and place the title labels for the main menu.
        title_main = CTkLabel(self, text="MAIN", font=self.app_fonts["font_size_40"], text_color="#FFFFFF").place(relx=0.5, y=50, anchor="center")
        title_menu = CTkLabel(self, text="MENU", font=self.app_fonts["font_size_40"], text_color="#FFFFFF").place(relx=0.5, y=100, anchor="center")
        
        
        # ---------------------------------------------------------------------------
        # ------------------------------- Controllers -------------------------------
        # ---------------------------------------------------------------------------
        
        # Initialize the add new task controller and assign it to the app_state_controller. 
        self.add_new_task_controller = AddNewTaskController(self.viewer_frame, self.app_fonts)
        app_state_controller.add_new_task_controller = self.add_new_task_controller
        
        # Initialize the week viewer controller and assign it to the app_state_controller.
        self.week_viewer_controller = WeekController(self.viewer_frame, self.app_fonts)
        app_state_controller.week_controller = self.week_viewer_controller

        # Initialize the general information controller and assign it to the app_state_controller.
        self.general_info_controller = GeneralInfoController(self.viewer_frame, self.app_fonts)
        app_state_controller.general_info_controller = self.general_info_controller
        
        # Show the control buttons
        self.show_the_control_buttons()
    
    
    # ---------------------------------------------------------------------------------
    # -------------------------------- Control Buttons --------------------------------
    # ---------------------------------------------------------------------------------
    
    # Show the control buttons for the main menu.
    def show_the_control_buttons(self):
        
        # Add new task button
        self.add_new_task_button = CTkButton(self,
                                        text="ADD NEW TASK",
                                        font=self.app_fonts["font_size_20"],
                                        fg_color="#1A2E3A",
                                        width=200,
                                        height=60,
                                        corner_radius=10,
                                        command=self.add_new_task,
                                        hover=0)
        self.add_new_task_button.place(relx=0.5, y=204, anchor="center")
        
        # Show week button 
        self.week_button = CTkButton(self,
                                text="WEEK",
                                font=self.app_fonts["font_size_20"],
                                fg_color="#1A2E3A",
                                width=200,
                                height=60,
                                corner_radius=10,
                                command=self.show_week,
                                hover=0)
        self.week_button.place(relx=0.5, y=289, anchor="center")

        # Show info button
        self.info_button = CTkButton(self,
                                text="INFO",
                                font=self.app_fonts["font_size_20"],
                                fg_color="#1A2E3A",
                                width=200,
                                height=60,
                                corner_radius=10,
                                command=self.show_info,
                                hover=0)
        self.info_button.place(relx=0.5, y=374, anchor="center")
    
    
    # ---------------------------------------------------------------------
    # ------------------------- Buttons' Commands -------------------------
    # ---------------------------------------------------------------------
    
    # Add new task button command
    def add_new_task(self):
        def add_new_task_panel_protocol():
                app_state_controller.change_app_tab("Add new task viewer")
                app_state_controller.task_panel_is_active = False
                self.ennable_buttons()
        
        self.change_fg_color_of_pressed_button(self.add_new_task_button)
        app_state_controller.change_app_tab("Add new task viewer")
        
        app_state_controller.add_new_task_controller_parameters_of_open_task_panel["Protocol function"] = add_new_task_panel_protocol
        app_state_controller.active_the_main_menu_buttons = self.ennable_buttons
        app_state_controller.disactive_the_main_menu_buttons = self.disable_buttons
        app_state_controller.add_new_task_controller_parameters_of_open_task_panel["Activater function"] = self.ennable_buttons
        app_state_controller.add_new_task_controller_parameters_of_open_task_panel["Disactiver function"] = self.disable_buttons
        
        self.add_new_task_controller.show_add_new_task_viewer(app_state_controller.task_tab)
        #self.add_new_task_controller.initialize_add_new_task_panel(add_new_task_panel_protocol, self.ennable_buttons)
        

    # Show week button command
    def show_week(self):
        self.change_fg_color_of_pressed_button(self.week_button)
        app_state_controller.change_app_tab("show_week_panel")
        app_state_controller.week_controller.show_week_viewer(app_state_controller.week_tab)
        
    # Show info button command    
    def show_info(self):
        self.change_fg_color_of_pressed_button(self.info_button)
        app_state_controller.change_app_tab("show_info_panel")
        app_state_controller.general_info_controller.show_general_information_viewer()


    # -------------------------------------------------------------------------------
    # --------------------- Main Menu Buttons' State Management ---------------------
    # -------------------------------------------------------------------------------
    
    # Change the foreground color of the pressed button and reset the others to their default color.
    def change_fg_color_of_pressed_button(self, button):
        for btn in [self.add_new_task_button, self.week_button, self.info_button]:
            btn.configure(fg_color="#1A2E3A")
            
        button.configure(fg_color="#546E7E")
    
    # Disable the main menu buttons to prevent user interaction.
    def disable_buttons(self):
        for btn in [self.add_new_task_button, self.week_button, self.info_button]:
            btn.configure(state="disabled")
            
    # Enable the main menu buttons to allow user interaction. 
    def ennable_buttons(self):
            for btn in [self.add_new_task_button, self.week_button, self.info_button]:
                btn.configure(state="normal")