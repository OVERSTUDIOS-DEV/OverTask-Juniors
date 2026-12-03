from customtkinter import CTk
from frames.credits_frame import CreditsFrame
from frames.main_menu_frame import MainMenuFrame
from frames.viewer_frame import ViewerFrame
from .app_state_controller import app_state_controller

# Show the credits frame 
def show_credits_frame(main_window):
    app_state_controller.change_app_tab("Credits")
    credits_frame = CreditsFrame(main_window)
    credits_frame.place(x=25, y=25)
    credits_frame.after(2000, lambda: show_main_menu(main_window))

# Show the main menu frame 
def show_main_menu(main_window: CTk):
    app_state_controller.change_app_tab("Main manu")
    
    clear_window(main_window)
    
    app_viewer_frame = ViewerFrame(main_window)
    app_viewer_frame.place(x=300, y=25)
        
    app_main_menu_frame = MainMenuFrame(main_window, app_viewer_frame)
    app_main_menu_frame.place(x=25, y=25)

    return app_main_menu_frame

# Clear all widgets from the main window
def clear_window(main_window: CTk):
    for widget in main_window.winfo_children():
        widget.destroy()


