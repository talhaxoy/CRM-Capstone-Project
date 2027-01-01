# ==========================
# COMMON COLORS
# ==========================

SIDEBAR = "#111827"
SIDEBAR_HOVER = "#1E293B"
PRIMARY = "#4F46E5"
ACCENT = "#818CF8"
BACKGROUND = "#F8FAFC"
CARD = "#FFFFFF"
BORDER = "#E2E8F0"
TEXT = "#0F172A"
SECONDARY_TEXT = "#64748B"


# ==========================
# PAGE ACCENT COLORS
# ==========================

PREFERENCES_PRIMARY = "#4F46E5"
APPLICATIONS_PRIMARY = "#0F766E"
MENTOR_PRIMARY = "#2563EB"
INTERVIEWS_PRIMARY = "#B45309"
ADMIN_PRIMARY = "#7C3AED"

APPLICATIONS_HOVER = "#0D9488"
APPLICATIONS_PRESSED = "#115E59"
APPLICATIONS_LIGHT = "#F0FDFA"


# ==========================
# SEMANTIC COLORS
# ==========================

SUCCESS = "#16A34A"
ERROR = "#DC2626"
WARNING = "#D97706"
INFO = "#2563EB"


# ==========================
# COMMON DIMENSIONS
# ==========================

SIDEBAR_WIDTH = 220
SIDEBAR_COLLAPSED_WIDTH = 64
BUTTON_HEIGHT = 42
BORDER_RADIUS = 8
FONT_FAMILY = "Segoe UI"

HEADER_HEIGHT = 44
DRAWER_MAX_WIDTH = 400
DRAWER_MIN_WIDTH = 260

TABLE_ROW_HEIGHT = 38
TABLE_COMPACT_ROW_HEIGHT = 28


# ==========================
# ANIMATION SETTINGS
# ==========================

SIDEBAR_ANIMATION_DURATION = 240
DRAWER_ANIMATION_DURATION = 250
TOAST_DURATION = 3000


# ==========================
# GLOBAL STYLESHEET
# ==========================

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