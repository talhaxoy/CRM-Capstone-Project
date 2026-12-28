# Common colors
SIDEBAR = "#111827"
SIDEBAR_HOVER = "#1E293B"
PRIMARY = "#4F46E5"
ACCENT = "#818CF8"
BACKGROUND = "#F8FAFC"
CARD = "#FFFFFF"
BORDER = "#E2E8F0"
TEXT = "#0F172A"
SECONDARY_TEXT = "#64748B"

# Common dimensions
SIDEBAR_WIDTH = 220
BUTTON_HEIGHT = 42
BORDER_RADIUS = 8
FONT_FAMILY = "Segoe UI"

MAIN_STYLE = f"""
    QMainWindow {{
        background-color: {BACKGROUND};
    }}

    QWidget {{
        font-family: "{FONT_FAMILY}";
        font-size: 14px;
        color: {TEXT};
    }}
"""