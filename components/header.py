from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel
from PyQt6.QtGui import QPixmap, QPainter, QPen, QColor
from PyQt6.QtCore import Qt


class Header(QFrame):
    def __init__(self):
        super().__init__()
        self.setObjectName("topHeader")
        self.setFixedHeight(44)
        self.is_admin = False
        self.page_styles = {
            "Preferences": ("settings", "#4F46E5"),
            "Preferences Admin": ("settings", "#7C3AED"),
            "Admin Preferences": ("settings", "#7C3AED"),
            "Applications": ("folder", "#0F766E"),
            "Mentor Interview": ("users", "#2563EB"),
            "Interviews": ("calendar", "#0369A1"),
            "Admin": ("shield", "#7C3AED"),
        }
        self.setup_ui()
        self.apply_styles()
        self.set_title("Preferences")

    def setup_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(18, 0, 18, 0)
        layout.setSpacing(9)
        self.home_icon = QLabel()
        self.home_icon.setFixedSize(18, 18)
        self.home_icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.home_icon.setPixmap(self.create_icon("home", "#64748B", 16))
        self.workspace_label = QLabel("Workspace")
        self.workspace_label.setObjectName("workspaceLabel")
        self.chevron = QLabel()
        self.chevron.setFixedSize(14, 18)
        self.chevron.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.chevron.setPixmap(self.create_icon("chevron", "#94A3B8", 14))
        self.page_icon = QLabel()
        self.page_icon.setFixedSize(18, 18)
        self.page_icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title = QLabel("Preferences")
        self.title.setObjectName("pageTitle")
        for widget in (self.home_icon, self.workspace_label, self.chevron,
                       self.page_icon, self.title):
            layout.addWidget(widget)
        layout.addStretch()

    def set_title(self, title):
        icon, color = self.page_styles.get(title, ("folder", "#64748B"))
        self.title.setText("Admin Preferences" if title == "Preferences Admin" else title)
        self.title.setStyleSheet(
            f"color: {color}; font-size: 13px; font-weight: 600; "
            "background: transparent; border: none;"
        )
        self.page_icon.setPixmap(self.create_icon(icon, color, 17))

    def set_role(self, is_admin):
        # Retained for compatibility; profile display now belongs to Sidebar.
        self.is_admin = bool(is_admin)

    def create_icon(self, icon_type, color, size=16):
        scale = 3
        pixmap = QPixmap(size * scale, size * scale)
        pixmap.setDevicePixelRatio(scale)
        pixmap.fill(Qt.GlobalColor.transparent)
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.scale(size / 24, size / 24)
        pen = QPen(QColor(color))
        pen.setWidthF(1.8)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
        painter.setPen(pen)
        if icon_type == "home":
            lines = [(3,11,12,3),(12,3,21,11),(5,10,5,21),(19,10,19,21),(5,21,19,21)]
            painter.drawRect(10,14,4,7)
        elif icon_type == "chevron":
            lines = [(9,6,15,12),(15,12,9,18)]
        elif icon_type == "folder":
            lines = [(3,6,9,6),(9,6,12,9),(12,9,21,9),(21,9,21,20),(21,20,3,20),(3,20,3,6)]
        elif icon_type == "users":
            lines = []
            painter.drawEllipse(5,3,7,7)
            painter.drawEllipse(15,5,5,5)
            painter.drawArc(2,12,13,10,0,180*16)
            painter.drawArc(13,12,9,10,0,180*16)
        elif icon_type == "calendar":
            painter.drawRoundedRect(3,5,18,16,2,2)
            lines = [(3,10,21,10),(8,3,8,7),(16,3,16,7)]
        elif icon_type == "shield":
            lines = [(12,3,21,7),(21,7,19,16),(19,16,12,22),(12,22,5,16),(5,16,3,7),(3,7,12,3)]
        elif icon_type == "settings":
            painter.drawEllipse(4,4,16,16)
            painter.drawEllipse(9,9,6,6)
            lines = [(12,1,12,4),(12,20,12,23),(1,12,4,12),(20,12,23,12)]
        else:
            lines = []
        for line in lines:
            painter.drawLine(*line)
        painter.end()
        return pixmap

    def apply_styles(self):
        self.setStyleSheet("""
            QFrame#topHeader { background-color: #FFFFFF; border: none; border-bottom: 1px solid #E2E8F0; }
            QLabel { background-color: transparent; border: none; }
            QLabel#workspaceLabel { color: #64748B; font-size: 12px; font-weight: 500; }
        """)
