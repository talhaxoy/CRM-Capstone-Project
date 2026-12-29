from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap, QPainter, QPen, QColor


class Header(QFrame):

    def __init__(self):
        super().__init__()

        self.setFixedHeight(36)
        self.setObjectName("topHeader")

        # Page icons and accent colors
        self.page_styles = {
            "Preferences": ("settings", "#4F46E5"),
            "Preferences Admin": ("shield", "#7C3AED"),
            "Admin Preferences": ("shield", "#7C3AED"),
            "Applications": ("folder", "#0F766E"),
            "Mentor Interview": ("users", "#2563EB"),
            "Interviews": ("calendar", "#B45309"),
            "Admin": ("shield", "#7C3AED"),
            "Admin Menu": ("shield", "#7C3AED"),
            "Login": ("users", "#4F46E5")
        }

        self.setup_ui()
        self.set_title("Preferences")
        self.set_role(False)

    def setup_ui(self):

        layout = QHBoxLayout(self)
        layout.setContentsMargins(24, 0, 24, 0)
        layout.setSpacing(8)

        # Home icon
        self.home_icon = QLabel()
        self.home_icon.setPixmap(
            self.create_icon("home", "#64748B")
        )

        # Workspace text
        self.workspace = QLabel("Workspace")
        self.workspace.setStyleSheet("""
            color: #64748B;
            font-size: 12px;
        """)

        # Chevron icon
        self.chevron = QLabel()
        self.chevron.setPixmap(
            self.create_icon("chevron", "#94A3B8")
        )

        # Current page icon and title
        self.page_icon = QLabel()
        self.title = QLabel("Preferences")
        self.role_badge = QLabel("USER")
        self.role_badge.setObjectName("roleBadge")

        layout.addWidget(self.home_icon)
        layout.addWidget(self.workspace)
        layout.addWidget(self.chevron)
        layout.addWidget(self.page_icon)
        layout.addWidget(self.title)
        layout.addStretch()
        layout.addWidget(self.role_badge)

        self.setStyleSheet("""
            QFrame#topHeader {
                background-color: #FFFFFF;
                border-bottom: 1px solid #E2E8F0;
            }

            QLabel {
                background-color: transparent;
                border: none;
            }

            QLabel#roleBadge {
                border-radius: 9px;
                padding: 2px 8px;
                min-height: 18px;
                font-size: 10px;
                font-weight: 700;
            }

            QLabel#roleBadge[role="user"] {
                color: #4338CA;
                background-color: #EEF2FF;
                border: 1px solid #C7D2FE;
            }

            QLabel#roleBadge[role="admin"] {
                color: #6D28D9;
                background-color: #F3E8FF;
                border: 1px solid #DDD6FE;
            }
        """)

    def set_title(self, title):

        icon, color = self.page_styles.get(
            title, ("folder", "#64748B")
        )

        self.title.setText(title)

        self.title.setStyleSheet(f"""
            color: {color};
            font-size: 12px;
            font-weight: 600;
        """)

        self.page_icon.setPixmap(
            self.create_icon(icon, color)
        )


    def set_role(self, is_admin):
        role = "admin" if is_admin else "user"
        self.role_badge.setText("ADMIN" if is_admin else "USER")
        self.role_badge.setProperty("role", role)
        self.role_badge.style().unpolish(self.role_badge)
        self.role_badge.style().polish(self.role_badge)
        self.role_badge.update()

    def create_icon(self, icon_type, color, size=16):

        pixmap = QPixmap(size, size)
        pixmap.fill(Qt.GlobalColor.transparent)

        painter = QPainter(pixmap)
        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        painter.scale(size / 24, size / 24)

        pen = QPen(QColor(color))
        pen.setWidthF(1.8)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)

        painter.setPen(pen)

        # Home icon
        if icon_type == "home":

            painter.drawLine(3, 11, 12, 3)
            painter.drawLine(12, 3, 21, 11)
            painter.drawLine(5, 10, 5, 21)
            painter.drawLine(19, 10, 19, 21)
            painter.drawLine(5, 21, 19, 21)
            painter.drawRect(10, 14, 4, 7)

        # Chevron icon
        elif icon_type == "chevron":

            painter.drawLine(9, 6, 15, 12)
            painter.drawLine(15, 12, 9, 18)

        # Applications icon
        elif icon_type == "folder":

            painter.drawLine(3, 6, 9, 6)
            painter.drawLine(9, 6, 12, 9)
            painter.drawLine(12, 9, 21, 9)
            painter.drawLine(21, 9, 21, 20)
            painter.drawLine(21, 20, 3, 20)
            painter.drawLine(3, 20, 3, 6)

        # Mentor interview icon
        elif icon_type == "users":

            painter.drawEllipse(5, 3, 7, 7)
            painter.drawEllipse(15, 5, 5, 5)
            painter.drawArc(2, 12, 13, 10, 0, 180 * 16)
            painter.drawArc(13, 12, 9, 10, 0, 180 * 16)

        # Interviews icon
        elif icon_type == "calendar":

            painter.drawRoundedRect(3, 5, 18, 16, 2, 2)
            painter.drawLine(3, 10, 21, 10)
            painter.drawLine(8, 3, 8, 7)
            painter.drawLine(16, 3, 16, 7)

        # Admin icon
        elif icon_type == "shield":

            painter.drawLine(12, 3, 21, 7)
            painter.drawLine(21, 7, 19, 16)
            painter.drawLine(19, 16, 12, 22)
            painter.drawLine(12, 22, 5, 16)
            painter.drawLine(5, 16, 3, 7)
            painter.drawLine(3, 7, 12, 3)

        # Preferences icon
        elif icon_type == "settings":

            painter.drawEllipse(4, 4, 16, 16)
            painter.drawEllipse(9, 9, 6, 6)
            painter.drawLine(12, 1, 12, 4)
            painter.drawLine(12, 20, 12, 23)
            painter.drawLine(1, 12, 4, 12)
            painter.drawLine(20, 12, 23, 12)

        painter.end()

        return pixmap