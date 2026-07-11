#!/usr/bin/env python3
"""
PyNotepad++ Tema Tanımları
"""

from PyQt6.QtGui import QColor


def _c(r, g, b):
    return QColor(r, g, b)


THEMES = {
    "light": {
        "name": "Light",
        "bg": "#ffffff", "fg": "#2c3e50",
        "panel_bg": "#f5f7fa", "border": "#dcdcdc",
        "accent": "#3498db", "tab_active": "#ffffff",
        "tab_inactive": "#e8ecf1", "editor_bg": "#fafafa",
        "line_number_bg": "#f0f0f0", "line_number_fg": "#9e9e9e",
        "statusbar_bg": "#3498db", "statusbar_fg": "#ffffff",
        "find_highlight": "#ffeaa7", "active_line_bg": "#f0f0f0",
    },
    "dark": {
        "name": "Dark",
        "bg": "#1e1e1e", "fg": "#cccccc",
        "panel_bg": "#252526", "border": "#3f3f46",
        "accent": "#007acc", "tab_active": "#1e1e1e",
        "tab_inactive": "#2d2d2d", "editor_bg": "#1e1e1e",
        "line_number_bg": "#252526", "line_number_fg": "#858585",
        "statusbar_bg": "#007acc", "statusbar_fg": "#ffffff",
        "find_highlight": "#ffd93d", "active_line_bg": "#2a2d2e",
    },
    "dracula": {
        "name": "Dracula",
        "bg": "#282a36", "fg": "#f8f8f2",
        "panel_bg": "#21222c", "border": "#44475a",
        "accent": "#bd93f9", "tab_active": "#282a36",
        "tab_inactive": "#1e1f29", "editor_bg": "#282a36",
        "line_number_bg": "#21222c", "line_number_fg": "#6272a4",
        "statusbar_bg": "#bd93f9", "statusbar_fg": "#ffffff",
        "find_highlight": "#50fa7b", "active_line_bg": "#44475a",
    },
    "solarized_light": {
        "name": "Solarized Light",
        "bg": "#fdf6e3", "fg": "#657b83",
        "panel_bg": "#eee8d5", "border": "#93a1a1",
        "accent": "#268bd2", "tab_active": "#fdf6e3",
        "tab_inactive": "#eee8d5", "editor_bg": "#fdf6e3",
        "line_number_bg": "#eee8d5", "line_number_fg": "#93a1a1",
        "statusbar_bg": "#268bd2", "statusbar_fg": "#ffffff",
        "find_highlight": "#b58900", "active_line_bg": "#eee8d5",
    },
    "monokai": {
        "name": "Monokai",
        "bg": "#272822", "fg": "#f8f8f2",
        "panel_bg": "#1e1f1c", "border": "#3e3d32",
        "accent": "#a6e22e", "tab_active": "#272822",
        "tab_inactive": "#1e1f1c", "editor_bg": "#272822",
        "line_number_bg": "#1e1f1c", "line_number_fg": "#75715e",
        "statusbar_bg": "#a6e22e", "statusbar_fg": "#000000",
        "find_highlight": "#fd971f", "active_line_bg": "#3e3d32",
    },
    "one_dark": {
        "name": "One Dark",
        "bg": "#282c34", "fg": "#abb2bf",
        "panel_bg": "#21252b", "border": "#3e4451",
        "accent": "#61afef", "tab_active": "#282c34",
        "tab_inactive": "#1e2127", "editor_bg": "#282c34",
        "line_number_bg": "#21252b", "line_number_fg": "#636d83",
        "statusbar_bg": "#61afef", "statusbar_fg": "#ffffff",
        "find_highlight": "#e5c07b", "active_line_bg": "#2c313c",
    },
    "nord": {
        "name": "Nord",
        "bg": "#2e3440", "fg": "#d8dee9",
        "panel_bg": "#3b4252", "border": "#434c5e",
        "accent": "#88c0d0", "tab_active": "#2e3440",
        "tab_inactive": "#3b4252", "editor_bg": "#2e3440",
        "line_number_bg": "#3b4252", "line_number_fg": "#4c566a",
        "statusbar_bg": "#88c0d0", "statusbar_fg": "#2e3440",
        "find_highlight": "#ebcb8b", "active_line_bg": "#3b4252",
    },
    "tokyo_night": {
        "name": "Tokyo Night",
        "bg": "#1a1b26", "fg": "#a9b1d6",
        "panel_bg": "#16161e", "border": "#292e42",
        "accent": "#7aa2f7", "tab_active": "#1a1b26",
        "tab_inactive": "#16161e", "editor_bg": "#1a1b26",
        "line_number_bg": "#16161e", "line_number_fg": "#3b4261",
        "statusbar_bg": "#7aa2f7", "statusbar_fg": "#1a1b26",
        "find_highlight": "#e0af68", "active_line_bg": "#292e42",
    },
    "github_dark": {
        "name": "GitHub Dark",
        "bg": "#0d1117", "fg": "#c9d1d9",
        "panel_bg": "#161b22", "border": "#30363d",
        "accent": "#58a6ff", "tab_active": "#0d1117",
        "tab_inactive": "#161b22", "editor_bg": "#0d1117",
        "line_number_bg": "#161b22", "line_number_fg": "#484f58",
        "statusbar_bg": "#58a6ff", "statusbar_fg": "#0d1117",
        "find_highlight": "#d29922", "active_line_bg": "#161b22",
    },
    "gruvbox_dark": {
        "name": "Gruvbox Dark",
        "bg": "#282828", "fg": "#ebdbb2",
        "panel_bg": "#3c3836", "border": "#504945",
        "accent": "#d65d0e", "tab_active": "#282828",
        "tab_inactive": "#3c3836", "editor_bg": "#282828",
        "line_number_bg": "#3c3836", "line_number_fg": "#665c54",
        "statusbar_bg": "#d65d0e", "statusbar_fg": "#282828",
        "find_highlight": "#fabd2f", "active_line_bg": "#3c3836",
    },
    "catppuccin_mocha": {
        "name": "Catppuccin Mocha",
        "bg": "#1e1e2e", "fg": "#cdd6f4",
        "panel_bg": "#181825", "border": "#313244",
        "accent": "#89b4fa", "tab_active": "#1e1e2e",
        "tab_inactive": "#181825", "editor_bg": "#1e1e2e",
        "line_number_bg": "#181825", "line_number_fg": "#6c7086",
        "statusbar_bg": "#89b4fa", "statusbar_fg": "#1e1e2e",
        "find_highlight": "#f9e2af", "active_line_bg": "#313244",
    },
}

CURRENT_THEME = "dracula"
