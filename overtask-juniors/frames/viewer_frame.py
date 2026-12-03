from customtkinter import CTkFrame, CTkLabel
from helpers import get_list_of_font_sizes
from theme import get_color

# ViewerFrame class represents the viewer screen of the application.
class ViewerFrame(CTkFrame):
    
    # Initialize the ViewerFrame with the specified master. 
    def __init__(self, master):
        super().__init__(master=master, width=475, height=450, fg_color=get_color("frame_bg"), corner_radius=20)
        app_fonts = get_list_of_font_sizes()
        main_welcome_message = CTkLabel(self, text="HELLO!", font=app_fonts["font_size_40"], text_color=get_color("text_primary"))
        main_welcome_message.place(relx=0.5, rely=0.5, anchor="center")

    # Clear the current view by destroying all child widgets of the ViewerFrame.
    def clear_frame(self):
        for widget in self.winfo_children():
            widget.destroy()