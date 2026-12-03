from customtkinter import CTkLabel, CTkFrame
from helpers import get_list_of_font_sizes
from theme import get_color

# CreditsFrame class represents the credits screen of the application.
class CreditsFrame(CTkFrame):
    def __init__(self, master):
        super().__init__(master=master, width=750, height=450, fg_color=get_color("window_bg"), corner_radius=20)
        font = get_list_of_font_sizes()

        # Studio (OVERSTUDIOS) name label
        CTkLabel(self, text="OVERSTUDIOS", font=font["font_size_64"], text_color=get_color("text_primary")).place(relx=0.5, y=210, anchor="center")
        
        # "Present" label
        CTkLabel(self, text="PRESENT", font=font["font_size_20"], text_color=get_color("text_primary")).place(relx=0.5, y=260, anchor="center")
    
