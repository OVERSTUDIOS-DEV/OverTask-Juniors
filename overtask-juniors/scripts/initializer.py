from customtkinter import CTk
from controllers.app_controllers.app_controller import show_credits_frame
from controllers.app_controllers.key_press_controller import key_press_controller

# Initialize the application
def initialize_app():
    app_main_window = configurate_main_window()
    show_credits_frame(app_main_window)
    
    return app_main_window

# Configure the main window (CTK) of the application
def configurate_main_window():
    main_window_configurations = CTk()
    main_window_configurations.title("OverTask Juniors v1.0 - beta 1")
    main_window_configurations.configure(fg_color="#223D4D")
    main_window_configurations.geometry("800x500")
    main_window_configurations.resizable(False, False)
    
    main_window_configurations.bind_all("<Key>", key_press_controller.filter_pressed_key)
    #!: bind ---> Only de main window will listen to key events, not the frames inside it.
    #!: bind_all ---> All the widgets inside the main window will listen to key events.
    
    return main_window_configurations
