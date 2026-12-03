from customtkinter import set_appearance_mode
from controllers.data_controllers.general_data_controller import load_general_data, update_theme

# ------------------------------------------------------------------------------------
# -------------------------- CENTRAL THEME DEFINITIONS -------------------------------
# ------------------------------------------------------------------------------------

# Every theme exposes the same tokens. Widgets must use get_color("token") instead of
# hardcoded hex values so the whole interface can switch palette consistently.
# "ocean" reproduces the original OverTask Juniors palette.
THEMES = {
    "ocean": {
        "label": "OverTask Ocean",
        "appearance_mode": "dark",
        "window_bg": "#223D4D",
        "frame_bg": "#3D5B6C",
        "surface": "#1A2E3A",
        "surface_hover": "#243D4D",
        "input_bg": "#223D4D",
        "text_primary": "#FFFFFF",
        "selected": "#546E7E",
        "complete": "#54967A",
        "complete_hover": "#61A78A",
        
        "cancel_delete" : "#54967A",
        "cancel_delete_hover" : "#61A78A",
        
        "edit": "#7A3B3B", 
        "edit_hover": "#8F4747",
    
        "edit_task" : "#B3A04E",
        "edit_task_hover" : "#DBC871",
        "edit_settings" : "#3D5B6C",
        "edit_settings_hover" : "#546E7E",
        
        "option_menu_hover" : "#2C495C",
        
        "danger": "#7A3B3B",
        "danger_hover": "#8F4747",
        "scrollbar": "#3D5B6C",
        "scrollbar_hover": "#2C495C",
        "dropdown_hover": "#3D5B6C",
        
        "red_border" : None,
        "yellow_border" : None,
        "green_border" : None,
        
        "border_width" : None
    },
    "dark_classic": {
        "label": "Dark Classic",
        "appearance_mode": "dark",
        "window_bg": "#0B0B0B",
        "frame_bg": "#1A1A1A",
        "surface": "#050505",
        "surface_hover": "#242424",
        "input_bg": "#111111",
        "text_primary": "#F5F5F5",
        "selected": "#4A4A4A",
        "complete": "#333333",
        "complete_hover": "#444444",
        "cancel_delete" : "#333333",
        "cancel_delete_hover" : "#444444", 
        "edit": "#333333",
        "edit_hover": "#444444",
        "edit_task" : "#333333",
        "edit_task_hover" : "#444444",
        "edit_settings" : "#1A1A1A",
        "edit_settings_hover" : "#4A4A4A",
        
        "option_menu_hover" : "#3A3A3A",
        
        "danger": "#333333",
        "danger_hover": "#444444",
        "scrollbar": "#2A2A2A",
        "scrollbar_hover": "#3A3A3A",
        "dropdown_hover": "#2A2A2A",
        
        "red_border" : "#CA0000",
        "yellow_border" : "#CE8D00",
        "green_border" : "#009238",
        
        "border_width" : 1.5
    },
    "light_classic": {
        "label": "Light Classic",
        "appearance_mode": "light",
        "window_bg": "#F2F2F2",
        "frame_bg": "#E4E4E4",
        "surface": "#FFFFFF",
        "surface_hover": "#D8D8D8",
        "input_bg": "#FFFFFF",
        "text_primary": "#111111",
        "selected": "#C8C8C8",
        "complete": "#DEDEDE",
        "complete_hover": "#CCCCCC",
        
        "cancel_delete" : "#DEDEDE",
        "cancel_delete_hover" : "#CCCCCC",
        
        "edit": "#DEDEDE",
        "edit_hover": "#CCCCCC",
        
        "edit_task" : "#DEDEDE",
        "edit_task_hover" : "#CCCCCC",
        "edit_settings" : "#E4E4E4",
        "edit_settings_hover" : "#C8C8C8",
        
        "option_menu_hover" : "#B0B0B0",
        
        
        "danger": "#DEDEDE",
        "danger_hover": "#CCCCCC",
        "scrollbar": "#C8C8C8",
        "scrollbar_hover": "#B0B0B0",
        "dropdown_hover": "#D0D0D0",
        
        "red_border" : "#CA0000",
        "yellow_border" : "#CE8D00",
        "green_border" : "#009238",
                
        "border_width" : 1.5
    },
    "sand": {
        "label": "OverTask Sand",
        "appearance_mode": "light",
        "window_bg": "#F4E9D8",
        "frame_bg": "#E8D5BC",
        "surface": "#F8EAD7",
        "surface_hover": "#D9BFA0",
        "input_bg": "#FFF8EF",
        "text_primary": "#3A2E24",
        "selected": "#D9BFA0",
        "complete": "#BFD8B8",
        "complete_hover": "#A9C9A0",
        
        "cancel_delete" : "#BFD8B8",
        "cancel_delete_hover" : "#A9C9A0",
        
        "edit": "#D9A6A6",
        "edit_hover": "#C98F8F",
        
        "edit_task" : "#E8D5BC",
        "edit_task_hover" : "#D6C1A3",
        "edit_settings" : "#E8D5BC",
        "edit_settings_hover" : "#D9BFA0",
        
        "option_menu_hover" : "#C9AE93",
        
        
        "danger": "#D9A6A6",
        "danger_hover": "#C98F8F",
        "scrollbar": "#D8C0A8",
        "scrollbar_hover": "#C9AE93",
        "dropdown_hover": "#E8D5BC",
        
        "red_border" : "#CA0000",
        "yellow_border" : "#CE8D00",
        "green_border" : "#009238",
                        
        "border_width" : None
    }
}

DEFAULT_THEME_NAME = "ocean"

# Compatibility aliases used by previously saved values or external code.
THEME_ALIASES = {"dark": "ocean"}

# Semantic button roles. Widgets pass a role to get_button_style() instead of repeating
# foreground, hover, border width and border colour parameters in every panel.
# Add new roles here when a new button meaning appears (for example "warning").
BUTTON_STYLES = {
    "success": {"fg": "complete", "hover": "complete_hover", "border": "green_border"},
    "danger": {"fg": "danger", "hover": "danger_hover", "border": "red_border"},
    "cancel": {"fg": "cancel_delete", "hover": "cancel_delete_hover", "border": "green_border"},
    "edit_task": {"fg": "edit_task", "hover": "edit_task_hover", "border": "yellow_border"},
    "edit": {"fg": "edit", "hover": "edit_hover", "border": "red_border"},
    "settings": {"fg": "edit_settings", "hover": "edit_settings_hover", "border": "yellow_border"},
    "neutral": {"fg": "surface"},
    "item": {"fg": "surface", "hover": "surface_hover"}
}

# Active palette name. It is updated by apply_theme().
_active_theme_name = DEFAULT_THEME_NAME


# Return a valid theme id, falling back to the default when the name is unknown.
def normalize_theme_name(theme_name) -> str:
    theme_name = THEME_ALIASES.get(theme_name, theme_name)
    if theme_name in THEMES:
        return theme_name
    return DEFAULT_THEME_NAME

# Return the currently active theme id.
def get_theme_name() -> str:
    return _active_theme_name

# Return {theme_id: visible_label} for option menus and settings views.
def get_available_themes() -> dict:
    return {name : theme["label"] for name, theme in THEMES.items()}

# Return any token from the active theme. Use this for non-colour values such as
# "border_width"; get_color() remains the semantic accessor for colours.
def get_theme_value(token : str):
    return THEMES[_active_theme_name][token]

# Return a colour token from the active theme.
def get_color(token : str) -> str:
    return get_theme_value(token)

# Return ready-to-use CTkButton parameters for a semantic role.
# "neutral" and "item" omit borders; action roles add the shared border width and their
# role-specific border colour. background_token is used when the button sits on a
# surface and needs an explicit bg_color (as in the task info panel).
def get_button_style(style_name : str, background_token=None) -> dict:
    style = BUTTON_STYLES[style_name]
    button_style = {"text_color": get_color("text_primary"),
                    "fg_color": get_color(style["fg"])}

    if "hover" in style:
        button_style["hover_color"] = get_color(style["hover"])
    if "border" in style:
        button_style["border_width"] = get_theme_value("border_width")
        button_style["border_color"] = get_color(style["border"])
    if background_token is not None:
        button_style["bg_color"] = get_color(background_token)

    return button_style

# Return the shared theme parameters for option menus. Settings menus additionally set
# an explicit dropdown text colour; the task form menus keep their previous behaviour.
def get_option_menu_style(include_dropdown_text=False) -> dict:
    option_menu_style = {"fg_color": get_color("input_bg"),
                         "button_color": get_color("surface"),
                         "button_hover_color": get_color("option_menu_hover"),
                         "text_color": get_color("text_primary"),
                         "dropdown_fg_color": get_color("input_bg"),
                         "dropdown_hover_color": get_color("dropdown_hover")}

    if include_dropdown_text:
        option_menu_style["dropdown_text_color"] = get_color("text_primary")

    return option_menu_style

# Apply a theme id and its CustomTkinter appearance mode.
def apply_theme(theme_name) -> str:
    global _active_theme_name

    _active_theme_name = normalize_theme_name(theme_name)
    set_appearance_mode(THEMES[_active_theme_name]["appearance_mode"])
    return _active_theme_name

# Read the persisted theme and apply it. Missing or invalid values fall back to ocean.
def load_saved_theme() -> str:
    try:
        saved_theme = load_general_data().get("theme", DEFAULT_THEME_NAME)
    except Exception:
        saved_theme = DEFAULT_THEME_NAME

    return apply_theme(saved_theme)

# Persist a theme first, then apply it. Returns False when the value is invalid or the
# write fails, so callers can avoid rebuilding the interface with an unsaved palette.
def save_theme(theme_name) -> bool:
    theme_name = THEME_ALIASES.get(theme_name, theme_name)
    if theme_name not in THEMES:
        return False

    try:
        update_theme(theme_name)
    except Exception:
        return False

    apply_theme(theme_name)
    return True
