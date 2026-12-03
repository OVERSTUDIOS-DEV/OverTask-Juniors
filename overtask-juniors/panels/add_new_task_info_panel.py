from tkinter import TclError
from customtkinter import CTkToplevel, CTkLabel, CTkButton, CTkFrame, CTkTextbox
from helpers import get_list_of_font_sizes, get_specific_task_of_the_week
from controllers.app_controllers.app_state_controller import app_state_controller
from controllers.data_controllers.weekly_data_controller import complete_a_task_and_update_weekly_data
from theme import get_color, get_button_style

# AddNewTaskInfoPanelController class manages the state of the Add New Task Info Panel.
class AddNewTaskInfoPanelController:
    def __init__(self):
        self.number_of_panels = 0
        # Registry of open panels by task id: {"task1": AddNewTaskInfoPanel, ...}
        # It prevents opening two panels for the same task and lets a deletion close
        # any window that still references the removed task.
        self.open_panels = {}

    # Register a newly created panel for its task id.
    def register_panel(self, task_id, panel):
        self.open_panels[task_id] = panel

    # Return the open panel for a task id, or None if it no longer exists.
    def get_open_panel(self, task_id):
        panel = self.open_panels.get(task_id)
        if panel is None:
            return None

        # A panel that is already closing stays hidden until its deferred destroy
        # runs, so it must not be reused or focused again.
        if getattr(panel, "is_closed", False):
            self.open_panels.pop(task_id, None)
            return None

        try:
            if panel.winfo_exists():
                return panel
        except Exception:
            pass

        # The window was destroyed without unregistering itself: clean the registry.
        self.open_panels.pop(task_id, None)
        return None

    # Remove a panel from the registry only if it is still the panel registered for it.
    def unregister_panel(self, task_id, panel):
        if self.open_panels.get(task_id) is panel:
            del self.open_panels[task_id]

    # Close every open panel associated with a task id.
    # Used after a hard delete so no stale panel can complete or edit the task.
    def close_panels_for_task(self, task_id, reactivate_main_menu=True):
        panel = self.get_open_panel(task_id)
        if panel is not None:
            panel.close_panel(reactivate_main_menu=reactivate_main_menu)
    
add_new_task_info_panel_controller = AddNewTaskInfoPanelController()

# AddNewTaskInfoPanel class represents the panel that displays detailed information about a specific task.
class AddNewTaskInfoPanel(CTkToplevel):
    
    # Configure the Add New Task Info Panel with the specified task to show.
    def __init__(self, task_to_show : str):
        super().__init__(fg_color=get_color("window_bg"))

        self.task_to_show_id = task_to_show
        self.task_to_show = get_specific_task_of_the_week(task_to_show)
        self.fonts = get_list_of_font_sizes()
        self.delete_confirmation_widgets = []
        self.is_closed = False
        self._destroy_after_id = None
        self._tracked_after_ids = set()
        self._edit_transition_in_progress = False
            
        self.title("Task Info")
        self.geometry("550x500")
        self.resizable(0,0)
        self.focus_force()
        self.protocol("WM_DELETE_WINDOW", self.protocol_function)

        # Create the main frame of the add new task panel
        self.put_add_new_task_info_panel_main_frame()
        self.put_add_new_task_info_panel_info_frame()
        self.put_all_info_of_the_task()
    
    
    # ----------------------------------------------------------------------------------
    # ------------------- Add New Task Info Panel Main Frame Widgets -------------------
    # ----------------------------------------------------------------------------------
    
    # Add New Task Info Panel Main Frame Configuration
    def put_add_new_task_info_panel_main_frame(self):
        self.add_new_task_panel_main_frame = CTkFrame(self,
                                                width=500,
                                                height=450,
                                                corner_radius=20,
                                                fg_color=get_color("frame_bg"))
        self.add_new_task_panel_main_frame.place(x=25, y=25)
        
    # Put Add New Task Info Panel Info Frame Configuration
    def put_add_new_task_info_panel_info_frame(self):
        self.add_new_task_info_panel_info_frame = CTkFrame(self.add_new_task_panel_main_frame,
                                                    width=450,
                                                    height=314,
                                                    corner_radius=20,
                                                    fg_color=get_color("surface"))
        self.add_new_task_info_panel_info_frame.place(x=25, y=111)
        
    # Put All Info of the Task
    def put_all_info_of_the_task(self):
        task_title = CTkLabel(master=self.add_new_task_panel_main_frame,
                              text=(self.task_to_show["title"]).upper(),
                              font=self.fonts["font_size_40"])
        
        task_title.place(relx=0.5, y=50, anchor="center")
        
        task_details_title = CTkLabel(master=self.add_new_task_info_panel_info_frame,
                                        text="DETAILS",
                                        font=self.fonts["font_size_20"])
        task_details_title.place(relx=0.5, y=40, anchor="center")
        
        task_details = CTkTextbox(master=self.add_new_task_info_panel_info_frame,      
                                  width=400,
                                  height=80,
                                  font=self.fonts["font_size_14"],
                                  fg_color=get_color("surface"),
                                  border_width=0,
                                  scrollbar_button_color=get_color("scrollbar"),
                                  scrollbar_button_hover_color=get_color("scrollbar_hover"),)
        
        task_details.insert("0.0", self.task_to_show["details"])
        task_details.configure(state="disabled")
        task_details.place(relx=0.5, y=115, anchor="center")
        
        task_deadline = CTkLabel(master=self.add_new_task_info_panel_info_frame,
                            text=f"DEADLINE: {self.task_to_show['deadline']}",
                            font=self.fonts["font_size_14"])
        task_deadline.place(relx=0.5, y=180, anchor="center")
        
        task_note = CTkLabel(master=self.add_new_task_info_panel_info_frame,
                            text=f"NOTE: {self.task_to_show['note']}",
                            font=self.fonts["font_size_14"])
        task_note.place(relx=0.5, y=220, anchor="center")
        
        # Action row: COMPLETE / EDIT / DELETE.
        # All three buttons are placed by place_action_buttons(), so the deletion
        # confirmation can hide them and restore them without duplicating coordinates.
        complete_task_button = CTkButton(master=self.add_new_task_panel_main_frame,
                                        width=135,
                                        height=40,
                                        text="COMPLETE",
                                        font=self.fonts["font_size_14"],
                                        corner_radius=10,
                                        command=lambda: self.comoplete_task_and_close_the_window(),
                                        **get_button_style("success", background_token="surface"))

        edit_task_button = CTkButton(master=self.add_new_task_panel_main_frame,
                                     width=135,
                                     height=40,
                                     text="EDIT",
                                     font=self.fonts["font_size_14"],
                                     corner_radius=10,
                                     command=lambda: self.edit_task_and_close_the_window(),
                                     **get_button_style("edit_task", background_token="surface"))

        delete_task_button = CTkButton(master=self.add_new_task_panel_main_frame,
                                       width=135,
                                       height=40,
                                       text="DELETE",
                                       font=self.fonts["font_size_14"],
                                       corner_radius=10,
                                       command=lambda: self.show_delete_confirmation(),
                                       **get_button_style("danger", background_token="surface"))

        self.edit_task_button = edit_task_button
        self.action_buttons = [complete_task_button, edit_task_button, delete_task_button]
        self.place_action_buttons()

    # Place or restore the COMPLETE / EDIT / DELETE row.
    def place_action_buttons(self):
        button_offsets = (-145, 0, 145)
        for button, offset in zip(self.action_buttons, button_offsets):
            button.place(relx=0.5, x=offset, y=380, anchor="center")

    
    # ------------------------------------------------------------------------------------------------
    # ----------------------------- Add New Task Info Panel Functionality -----------------------------
    # -------------------------------------------------------------------------------------------------
    
    # Check whether the task still exists in weekly_data.json.
    def task_still_exists(self):
        try:
            get_specific_task_of_the_week(self.task_to_show_id)
            return True
        except KeyError:
            return False

    # If the task was deleted while this panel was open, close every panel associated
    # with that task id and refresh the viewer. This prevents stale windows from trying
    # to complete or edit a missing task.
    def close_if_task_is_missing(self):
        if self.task_still_exists():
            return False

        add_new_task_info_panel_controller.close_panels_for_task(self.task_to_show_id)
        app_state_controller.add_new_task_controller.show_add_new_task_viewer(app_state_controller.task_tab)
        return True

    # Complete the task and close the window, updating the weekly data accordingly.
    def comoplete_task_and_close_the_window(self):
        if self.close_if_task_is_missing():
            return

        complete_a_task_and_update_weekly_data(self.task_to_show_id)
        app_state_controller.add_new_task_controller.show_add_new_task_viewer(app_state_controller.task_tab)
        self.close_panel()

    # Open AddNewTaskPanel in edit mode and close this info panel.
    # The edit panel is opened first: it disables the main menu and marks the task panel
    # as active. If it cannot be opened, the info panel stays open and usable.
    def edit_task_and_close_the_window(self):
        if self.is_closed or self._edit_transition_in_progress:
            return

        # Disable the button before creating another modal, so repeated clicks cannot
        # queue more edit panels while this window is being hidden.
        self._edit_transition_in_progress = True
        try:
            self.edit_task_button.configure(state="disabled")
        except TclError:
            pass

        if self.close_if_task_is_missing():
            return

        try:
            edit_panel_opened = app_state_controller.add_new_task_controller.open_edit_task_panel(self.task_to_show_id)
        except TclError:
            edit_panel_opened = False

        if edit_panel_opened:
            edit_panel = getattr(app_state_controller.add_new_task_controller, "add_new_task_panel", None)
            # The edit panel already disabled the main menu, so do not re-enable it here.
            # Focus moves to the edit panel, not back to the hidden info panel.
            self.close_panel(reactivate_main_menu=False, focus_target=edit_panel)
        else:
            self._edit_transition_in_progress = False
            try:
                if self.winfo_exists():
                    self.edit_task_button.configure(state="normal")
            except TclError:
                pass

    # Show an inline delete confirmation inside this same panel (no extra Toplevel).
    def show_delete_confirmation(self):
        if self.close_if_task_is_missing():
            return

        for button in self.action_buttons:
            button.place_forget()

        confirmation_label = CTkLabel(master=self.add_new_task_panel_main_frame,
                                      text="¿BORRAR ESTA TAREA?",
                                      font=self.fonts["font_size_20"],
                                      bg_color=get_color("surface"))

        confirm_button = CTkButton(master=self.add_new_task_panel_main_frame,
                                   width=170,
                                   height=40,
                                   text="SÍ",
                                   font=self.fonts["font_size_14"],
                                   corner_radius=10,
                                   command=lambda: self.delete_task_and_close_the_window(),
                                   **get_button_style("danger", background_token="surface"))

        cancel_button = CTkButton(master=self.add_new_task_panel_main_frame,
                                  width=170,
                                  height=40,
                                  text="NO",
                                  font=self.fonts["font_size_14"],
                                  corner_radius=10,
                                  command=lambda: self.hide_delete_confirmation(),
                                  **get_button_style("cancel", background_token="surface"))

        confirmation_label.place(relx=0.5, y=330, anchor="center")
        confirm_button.place(relx=0.5, x=-92.5, y=380, anchor="center")
        cancel_button.place(relx=0.5, x=92.5, y=380, anchor="center")
        self.delete_confirmation_widgets = [confirmation_label, confirm_button, cancel_button]

    # Cancel the deletion and restore the normal action row.
    def hide_delete_confirmation(self):
        for widget in self.delete_confirmation_widgets:
            widget.destroy()
        self.delete_confirmation_widgets = []
        self.place_action_buttons()

    # Confirm the deletion: remove the task, refresh the viewer and close every panel
    # that still references the deleted task id.
    def delete_task_and_close_the_window(self):
        app_state_controller.add_new_task_controller.delete_task_created(self.task_to_show_id)
        add_new_task_info_panel_controller.close_panels_for_task(self.task_to_show_id)

    # Move focus to another widget only while that widget still exists.
    def _safe_focus(self, widget):
        try:
            if widget is not None and widget.winfo_exists():
                widget.focus_set()
        except TclError:
            pass

    # Cancel callbacks scheduled by this panel before destroying its widgets.
    def _cancel_tracked_after_callbacks(self):
        for after_id in list(self._tracked_after_ids):
            try:
                self.after_cancel(after_id)
            except TclError:
                pass
        self._tracked_after_ids.clear()

    # Destroy the window only after CustomTkinter has processed its pending focus and
    # click callbacks. The window has already been withdrawn at this point.
    def _finalize_destroy(self):
        self._destroy_after_id = None
        self._cancel_tracked_after_callbacks()

        try:
            if self.winfo_exists():
                self.destroy()
        except TclError:
            pass

    # Defer the real destroy so internal CTkButton callbacks do not target widgets that
    # were removed during the click that started this close.
    def _schedule_destroy(self):
        if self._destroy_after_id is not None:
            return

        try:
            self._destroy_after_id = self.after(75, self._finalize_destroy)
        except TclError:
            self._finalize_destroy()

    # Centralized, idempotent close: unregister the panel, update the counter and
    # optionally re-enable the main menu. Focus is moved out safely, the window is
    # withdrawn immediately and the real destroy is deferred.
    def close_panel(self, reactivate_main_menu=True, focus_target=None):
        if self.is_closed:
            return

        self.is_closed = True
        add_new_task_info_panel_controller.unregister_panel(self.task_to_show_id, self)
        add_new_task_info_panel_controller.number_of_panels = max(
            0, add_new_task_info_panel_controller.number_of_panels - 1
        )

        self._safe_focus(focus_target if focus_target is not None else self.master)

        try:
            self.withdraw()
        except TclError:
            pass

        if reactivate_main_menu:
            try:
                app_state_controller.add_new_task_controller_parameters_of_open_task_panel["Activater function"]()
            except TclError:
                pass

        self._cancel_tracked_after_callbacks()
        self._schedule_destroy()

    # Protocol function to handle the closing of the panel.
    def protocol_function(self):
        self.close_panel()
    
