
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel
from PyQt6.QtGui import QPixmap, QPainter, QPen, QColor
from PyQt6.QtCore import Qt


class Header(QFrame):

    def __init__(self):
        super().__init__()

        self.setObjectName("topHeader")
        self.setFixedHeight(44)

        self.page_styles = {
            "Preferences": ("settings", "#4F46E5"),
            "Preferences Admin": ("settings", "#7C3AED"),
            "Admin Preferences": ("settings", "#7C3AED"),
            "Applications": ("folder", "#0F766E"),
            "Mentor Interview": ("users", "#2563EB"),
            "Interviews": ("calendar", "#B45309"),
            "Admin": ("shield", "#7C3AED")
        }

        self.setup_ui()
        self.apply_styles()
        self.set_title("Preferences")
        self.set_role(False)

    # ==========================
    # HEADER LAYOUT
    # ==========================

    def setup_ui(self):

        layout = QHBoxLayout(self)
        layout.setContentsMargins(18, 0, 18, 0)
        layout.setSpacing(9)

        # Workspace icon
        self.home_icon = QLabel()
        self.home_icon.setFixedSize(18, 18)
        self.home_icon.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.home_icon.setPixmap(
            self.create_icon("home", "#64748B", 16)
        )

        # Workspace label
        self.workspace_label = QLabel("Workspace")
        self.workspace_label.setObjectName("workspaceLabel")

        # Breadcrumb separator
        self.chevron = QLabel()
        self.chevron.setFixedSize(14, 18)
        self.chevron.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.chevron.setPixmap(
            self.create_icon("chevron", "#94A3B8", 14)
        )

        # Current page icon
        self.page_icon = QLabel()
        self.page_icon.setFixedSize(18, 18)
        self.page_icon.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        # Current page title
        self.title = QLabel("Preferences")
        self.title.setObjectName("pageTitle")

        # Profile avatar
        self.role_badge = QLabel("U")
        self.role_badge.setObjectName("roleBadge")
        self.role_badge.setFixedSize(30, 30)

        self.role_badge.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        # Layout
        layout.addWidget(self.home_icon)
        layout.addWidget(self.workspace_label)
        layout.addWidget(self.chevron)
        layout.addWidget(self.page_icon)
        layout.addWidget(self.title)

        layout.addStretch()

        layout.addWidget(self.role_badge)

    # ==========================
    # PAGE TITLE
    # ==========================

    def set_title(self, title):

        icon, color = self.page_styles.get(
            title, ("folder", "#64748B")
        )

        display_title = title

        if title == "Preferences Admin":
            display_title = "Admin Preferences"

        self.title.setText(display_title)

        self.title.setStyleSheet(f"""
            color: {color};
            font-size: 13px;
            font-weight: 600;
            background-color: transparent;
            border: none;
        """)

        self.page_icon.setPixmap(
            self.create_icon(icon, color, 17)
        )

    # ==========================
    # PROFILE AVATAR
    # ==========================

    def set_role(self, is_admin):

        role = "admin" if is_admin else "user"

        self.role_badge.setText(
            "A" if is_admin else "U"
        )

        self.role_badge.setToolTip(
            "Administrator" if is_admin else "Standard User"
        )

        self.role_badge.setProperty("role", role)

        self.role_badge.style().unpolish(
            self.role_badge
        )

        self.role_badge.style().polish(
            self.role_badge
        )

        self.role_badge.update()

    # ==========================
    # ICON GENERATOR
    # ==========================

    def create_icon(self, icon_type, color, size=16):

        scale = 3

        pixmap = QPixmap(size * scale, size * scale)
        pixmap.setDevicePixelRatio(scale)
        pixmap.fill(Qt.GlobalColor.transparent)

        painter = QPainter(pixmap)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        painter.scale(size / 24, size / 24)

        pen = QPen(QColor(color))
        pen.setWidthF(1.8)

        pen.setCapStyle(
            Qt.PenCapStyle.RoundCap
        )

        pen.setJoinStyle(
            Qt.PenJoinStyle.RoundJoin
        )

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

            painter.drawArc(
                2, 12, 13, 10, 0, 180 * 16
            )

            painter.drawArc(
                13, 12, 9, 10, 0, 180 * 16
            )

        # Interviews icon
        elif icon_type == "calendar":

            painter.drawRoundedRect(
                3, 5, 18, 16, 2, 2
            )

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

    # ==========================
    # HEADER STYLING
    # ==========================

    def apply_styles(self):

        self.setStyleSheet("""

            QFrame#topHeader {
                background-color: #FFFFFF;
                border: none;
                border-bottom: 1px solid #E2E8F0;
            }

            QLabel {
                background-color: transparent;
                border: none;
            }

            QLabel#workspaceLabel {
                color: #64748B;
                font-size: 12px;
                font-weight: 500;
            }

            QLabel#roleBadge {
                border-radius: 15px;
                padding: 0px;
                font-size: 13px;
                font-weight: 700;
            }

            QLabel#roleBadge[role="user"] {
                color: #C7D2FE;
                background-color: #312E81;
                border: none;
            }

            QLabel#roleBadge[role="admin"] {
                color: #E9D5FF;
                background-color: #581C87;
                border: none;
            }

        """)
