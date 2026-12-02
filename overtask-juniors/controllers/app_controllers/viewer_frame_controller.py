from helpers import get_list_of_font_sizes

# Denfining ViewerFrameController class
class ViewerFrameController:
    
    # Configuration of ViewerFrameController class
    def __init__(self, viewer_frame):
        self.viewer_frame = viewer_frame
        self.fonts = get_list_of_font_sizes()

    # This function clear all the widgets into ViewerFrameController
    def clean_up_viewer_frame(self):
        for widget in self.viewer_frame.winfo_children():
            widget.destroy()
        