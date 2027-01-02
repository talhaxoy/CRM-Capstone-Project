from PyQt6.QtWidgets import (
    QFrame,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QMenu,
    QWidgetAction,
    QSizePolicy
)

from PyQt6.QtCore import (
    Qt,
    QSize,
    QVariantAnimation,
    QEasingCurve,
    QPropertyAnimation,
    QPoint,
    QPointF, QRectF,
    pyqtSignal
)

from PyQt6.QtGui import (
    QIcon,
    QPixmap,
    QPainter,
    QPen,
    QColor,
    QGuiApplication, QLinearGradient, QFont
)

from styles import SIDEBAR, SIDEBAR_WIDTH, PRIMARY, ACCENT


class ProfileCard(QFrame):
    clicked = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setAccessibleName("Current account profile")

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            event.accept()
        else:
            super().mousePressEvent(event)

    def mouseReleaseEvent(self, event):
        if (event.button() == Qt.MouseButton.LeftButton
                and self.rect().contains(event.position().toPoint())):
            self.clicked.emit()
            event.accept()
        else:
            super().mouseReleaseEvent(event)

    def keyPressEvent(self, event):
        if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter, Qt.Key.Key_Space):
            self.clicked.emit()
            event.accept()
        else:
            super().keyPressEvent(event)


class Sidebar(QFrame):

    def __init__(self):
        super().__init__()

        self.expanded_width = SIDEBAR_WIDTH
        self.collapsed_width = 64
        self.is_collapsed = False
        self.is_admin = False
        self.is_logged_in = False
        self.active_page = "preferences"

        self.setFixedWidth(self.expanded_width)
        self.setObjectName("sidebar")

        self.setup_ui()
        self.setup_profile_menu()
        self.setup_animation()
        self.apply_styles()
        self.set_role(False)
        self.set_active_page("preferences")

    # ==========================================
    # UI SETUP
    # ==========================================

    def setup_ui(self):

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(10, 18, 10, 14)
        self.main_layout.setSpacing(6)

        # Logo section
        self.brand_layout = QHBoxLayout()
        self.brand_layout.setSpacing(10)

        self.logo_icon = QLabel()
        self.logo_icon.setObjectName("logoIcon")
        self.logo_icon.setFixedSize(38, 38)
        self.logo_icon.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )
        self.logo_icon.setPixmap(
            self.create_nexus_logo(38)
        )

        self.brand_text = QWidget()
        brand_text_layout = QVBoxLayout(self.brand_text)
        brand_text_layout.setContentsMargins(0, 0, 0, 0)
        brand_text_layout.setSpacing(2)

        self.logo = QLabel("NEXUS")
        self.logo.setObjectName("brandTitle")
        font = QFont("Segoe UI")
        font.setLetterSpacing(QFont.SpacingType.AbsoluteSpacing, 2)
        self.logo.setFont(font)

        self.brand_subtitle = QLabel("C R M")
        self.brand_subtitle.setObjectName("brandSubtitle")

        brand_text_layout.addWidget(self.logo)
        brand_text_layout.addWidget(self.brand_subtitle)

        self.brand_layout.addWidget(self.logo_icon)
        self.brand_layout.addWidget(self.brand_text, 1)

        self.main_layout.addLayout(self.brand_layout)
        self.main_layout.addSpacing(12)

        # Collapse button
        self.toggle_btn = QPushButton("Collapse sidebar")
        self.toggle_btn.setObjectName("toggleButton")
        self.toggle_btn.setFixedHeight(34)
        self.toggle_btn.setIcon(
            QIcon(self.create_icon("collapse", "#94A3B8"))
        )
        self.toggle_btn.setToolTip("Collapse sidebar")
        self.toggle_btn.setCursor(
            Qt.CursorShape.PointingHandCursor
        )
        self.toggle_btn.clicked.connect(self.toggle_sidebar)

        self.main_layout.addWidget(self.toggle_btn)
        self.main_layout.addSpacing(6)
        self.main_layout.addWidget(self.create_separator())
        self.main_layout.addSpacing(8)

        # Workspace section
        self.workspace_label = QLabel("WORKSPACE")
        self.workspace_label.setObjectName("sectionLabel")
        self.main_layout.addWidget(self.workspace_label)

        self.preferences_btn = self.create_button(
            "Preferences", "dashboard"
        )

        self.applications_btn = self.create_button(
            "Applications", "folder"
        )

        self.mentor_btn = self.create_button(
            "Mentor Interview", "users"
        )

        self.interviews_btn = self.create_button(
            "Interviews", "calendar"
        )

        self.main_layout.addWidget(self.preferences_btn)
        self.main_layout.addWidget(self.applications_btn)
        self.main_layout.addWidget(self.mentor_btn)
        self.main_layout.addWidget(self.interviews_btn)

        # Admin section
        self.management_section = QWidget()
        management_layout = QVBoxLayout(
            self.management_section
        )
        management_layout.setContentsMargins(0, 10, 0, 0)
        management_layout.setSpacing(6)

        self.management_label = QLabel("MANAGEMENT")
        self.management_label.setObjectName("sectionLabel")

        self.admin_btn = self.create_button(
            "Admin", "shield"
        )

        management_layout.addWidget(self.management_label)
        management_layout.addWidget(self.admin_btn)

        self.main_layout.addWidget(self.management_section)
        self.main_layout.addStretch()

        # Profile section
        self.main_layout.addWidget(self.create_separator())
        self.main_layout.addSpacing(8)

        self.profile_card = ProfileCard()
        self.profile_card.clicked.connect(self.toggle_profile)
        self.profile_card.setToolTip("View current account")
        self.profile_card.setObjectName("profileCard")

        profile_layout = QHBoxLayout(self.profile_card)
        profile_layout.setContentsMargins(4, 8, 4, 8)
        profile_layout.setSpacing(8)

        self.avatar = QLabel("U")
        self.avatar.setObjectName("avatar")
        self.avatar.setFixedSize(34, 34)
        self.avatar.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.profile_text = QWidget()
        profile_text_layout = QVBoxLayout(self.profile_text)
        profile_text_layout.setContentsMargins(0, 0, 0, 0)
        profile_text_layout.setSpacing(3)

        self.profile_name = QLabel("User")
        self.profile_name.setObjectName("profileName")
        self.profile_name.setTextFormat(Qt.TextFormat.PlainText)
        self.profile_name.setMinimumWidth(0)
        self.profile_name.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)

        self.profile_role = QLabel("Standard account")
        self.profile_role.setObjectName("profileRole")

        profile_text_layout.addWidget(self.profile_name)
        profile_text_layout.addWidget(self.profile_role)

        profile_layout.addWidget(self.avatar)
        profile_layout.addWidget(self.profile_text, 1)

        # Mouse clicks on labels are handled by the card itself.
        self.avatar.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self.profile_text.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self.main_layout.addWidget(self.profile_card)

        # Logout button
        self.logout_btn = self.create_button(
            "Logout", "logout"
        )
        self.logout_btn.setObjectName("logoutButton")

        self.main_layout.addWidget(self.logout_btn)

        # Navigation mapping
        self.navigation_buttons = {
            "preferences": self.preferences_btn,
            "applications": self.applications_btn,
            "mentor_interview": self.mentor_btn,
            "interviews": self.interviews_btn,
            "admin": self.admin_btn
        }

        self.button_icons = {
            self.preferences_btn: "dashboard",
            self.applications_btn: "folder",
            self.mentor_btn: "users",
            self.interviews_btn: "calendar",
            self.admin_btn: "shield",
            self.logout_btn: "logout"
        }

        self.all_buttons = [
            self.preferences_btn,
            self.applications_btn,
            self.mentor_btn,
            self.interviews_btn,
            self.admin_btn,
            self.logout_btn
        ]

    # ==========================================
    # BUTTON FACTORY
    # ==========================================

    def create_button(self, text, icon_name):

        button = QPushButton(text)
        button.setObjectName("sidebarButton")
        button.setFixedHeight(44)

        button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        button.setIcon(
            QIcon(self.create_icon(icon_name, "#94A3B8"))
        )

        button.setIconSize(QSize(20, 20))
        button.setToolTip(text)
        button.setAccessibleName(text)

        button.setProperty("fullText", text)
        button.setProperty("active", False)
        button.setProperty("collapsed", False)

        return button

    def create_separator(self):

        separator = QFrame()
        separator.setObjectName("sidebarSeparator")
        separator.setFixedHeight(1)

        return separator

    # ==========================================
    # ACTIVE PAGE
    # ==========================================

    def set_active_page(self, page_name):

        self.close_profile()
        page_colors = {
            "preferences": ("#312E81", "#818CF8", "#C7D2FE"),
            "preferences_admin": ("#4C1D95", "#A78BFA", "#DDD6FE"),
            "applications": ("#134E4A", "#2DD4BF", "#99F6E4"),
            "mentor_interview": ("#1E3A8A", "#60A5FA", "#BFDBFE"),
            "interviews": ("#0C4A6E", "#38BDF8", "#BAE6FD"),
            "admin": ("#4C1D95", "#A78BFA", "#DDD6FE")
        }

        background, accent, icon_color = page_colors.get(
            page_name, ("#312E81", "#818CF8", "#C7D2FE")
        )

        if page_name == "preferences_admin":
            page_name = "preferences"

        self.active_page = page_name

        active_button = self.navigation_buttons.get(page_name)

        for button in self.navigation_buttons.values():

            is_active = button is active_button

            button.setProperty("active", is_active)

            if is_active:
                button.setStyleSheet(f"""
                    QPushButton#sidebarButton {{
                        background-color: {background};
                        color: #FFFFFF;
                        border-left: 3px solid {accent};
                        font-weight: 600;
                    }}
                """)
            else:
                button.setStyleSheet("")

            color = icon_color if is_active else "#94A3B8"

            button.setIcon(
                QIcon(
                    self.create_icon(
                        self.button_icons[button],
                        color
                    )
                )
            )

            self.refresh_style(button)

        self.logout_btn.setIcon(
            QIcon(self.create_icon("logout", "#F87171"))
        )

    # ==========================================
    # USER ROLE
    # ==========================================

    def _sync_profile_from_window(self):
        window = self.window()
        if window is self:
            return
        self.is_logged_in = bool(getattr(window, "is_logged_in", False))
        if not self.is_logged_in:
            self.close_profile()

    def set_role(self, is_admin):
        self._sync_profile_from_window()
        self.is_admin = bool(is_admin)
        self.management_section.setVisible(self.is_admin)
        self.admin_btn.setVisible(self.is_admin)
        role = "Admin" if self.is_admin else "User"
        account = "Administrator account" if self.is_admin else "Standard account"
        name = role
        initials = "A" if self.is_admin else "U"
        self.avatar.setText(initials or "?")
        self.profile_name.setText(name)
        self.profile_role.setText(account)
        self.profile_card.setToolTip(f"{name} — {account}")
        self.profile_card.setAccessibleName(f"View profile: {name}")
        self.avatar.setProperty("admin", self.is_admin)
        self.refresh_style(self.avatar)

        self.popup_name.setText(name)
        self.popup_role.setText(account)
        self.popup_avatar.setText(initials or "?")
        bg, fg = ("#581C87", "#E9D5FF") if self.is_admin else ("#312E81", "#C7D2FE")
        self.popup_avatar.setStyleSheet(
            f"background: {bg}; color: {fg}; border-radius: 18px; "
            "font-size: 15px; font-weight: 700;"
        )
        self.popup_session.setText("Active session" if self.is_logged_in else "Signed out")

    def set_session(self, username, is_admin, is_logged_in=True):
        self.close_profile()
        self.is_logged_in = bool(is_logged_in)
        self.set_role(bool(is_admin) if self.is_logged_in else False)

    # ==========================================
    # CURRENT USER PROFILE
    # ==========================================

    def setup_profile_menu(self):
        self.profile_menu = QMenu(self)
        self.profile_menu.setFixedWidth(244)
        self.profile_menu.setStyleSheet("""
            QMenu {
                background-color: #1E293B;
                border: 1px solid #475569;
                border-radius: 10px;
                padding: 4px;
            }
            QMenu::item { background: transparent; padding: 0px; }
            QMenu::item:selected { background: transparent; }
        """)
        card = QWidget(self.profile_menu)
        card.setStyleSheet("background: transparent; border: none;")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(9)

        heading = QHBoxLayout()
        heading.setSpacing(10)
        self.popup_avatar = QLabel("U")
        self.popup_avatar.setFixedSize(36, 36)
        self.popup_avatar.setAlignment(Qt.AlignmentFlag.AlignCenter)
        heading.addWidget(self.popup_avatar, alignment=Qt.AlignmentFlag.AlignTop)

        info = QVBoxLayout()
        info.setSpacing(3)
        self.popup_name = QLabel()
        self.popup_name.setTextFormat(Qt.TextFormat.PlainText)
        self.popup_name.setWordWrap(True)
        self.popup_name.setStyleSheet("color: #FFFFFF; font-size: 14px; font-weight: 700;")
        self.popup_role = QLabel()
        self.popup_role.setStyleSheet("color: #CBD5E1; font-size: 11px;")
        info.addWidget(self.popup_name)
        info.addWidget(self.popup_role)
        heading.addLayout(info, 1)
        layout.addLayout(heading)

        line = QFrame()
        line.setFixedHeight(1)
        line.setStyleSheet("background: #334155; border: none;")
        layout.addWidget(line)

        session_row = QHBoxLayout()
        session_row.setSpacing(7)
        dot = QLabel()
        dot.setFixedSize(7, 7)
        dot.setStyleSheet("background: #34D399; border-radius: 3px;")
        self.popup_session = QLabel()
        self.popup_session.setStyleSheet("color: #86EFAC; font-size: 12px;")
        session_row.addWidget(dot)
        session_row.addWidget(self.popup_session)
        session_row.addStretch()
        layout.addLayout(session_row)

        action = QWidgetAction(self.profile_menu)
        action.setDefaultWidget(card)
        self.profile_menu.addAction(action)

        self.profile_animation = QPropertyAnimation(self.profile_menu, b"windowOpacity", self)
        self.profile_animation.setDuration(180)
        self.profile_animation.setEasingCurve(QEasingCurve.Type.OutCubic)
        self.profile_menu.aboutToHide.connect(self._profile_hidden)

    def toggle_profile(self):
        if not self.is_logged_in:
            return
        if self.profile_menu.isVisible():
            self.close_profile()
            return

        self.profile_menu.ensurePolished()
        self.profile_menu.adjustSize()
        anchor = self.profile_card.mapToGlobal(QPoint(0, 0))
        size = self.profile_menu.sizeHint()
        popup_width = self.profile_menu.width()
        screen = QGuiApplication.screenAt(anchor) or self.screen()
        area = screen.availableGeometry()
        # Prefer an anchored popover above the existing bottom card.
        x = self.profile_card.mapToGlobal(QPoint(0, 0)).x()
        if self.is_collapsed:
            x += self.profile_card.width() + 8
        x = max(area.left(), min(x, area.right() - popup_width + 1))
        y = max(area.top(), anchor.y() - size.height() - 8)

        self.profile_card.setProperty("open", True)
        self.refresh_style(self.profile_card)
        self.profile_animation.stop()
        self.profile_menu.setWindowOpacity(0.0)
        self.profile_menu.popup(QPoint(x, y))
        self.profile_animation.setStartValue(0.0)
        self.profile_animation.setEndValue(1.0)
        self.profile_animation.start()

    def close_profile(self):
        if self.profile_menu.isVisible():
            self.profile_menu.hide()

    def _profile_hidden(self):
        self.profile_menu.setAttribute(Qt.WidgetAttribute.WA_NoMouseReplay, True)
        self.profile_animation.stop()
        self.profile_menu.setWindowOpacity(1.0)
        self.profile_card.setProperty("open", False)
        self.refresh_style(self.profile_card)

    def hideEvent(self, event):
        if hasattr(self, "profile_menu"):
            self.close_profile()
        super().hideEvent(event)

    # ==========================================
    # COLLAPSE ANIMATION
    # ==========================================

    def setup_animation(self):

        self.width_animation = QVariantAnimation(self)

        self.width_animation.setDuration(240)

        self.width_animation.setEasingCurve(
            QEasingCurve.Type.InOutCubic
        )

        self.width_animation.valueChanged.connect(
            self.update_sidebar_width
        )

        self.width_animation.finished.connect(
            self.finish_animation
        )

    def update_sidebar_width(self, value):

        self.setFixedWidth(int(value))

    def toggle_sidebar(self):

        self.close_profile()
        self.width_animation.stop()

        self.is_collapsed = not self.is_collapsed

        # Hide text during width transition
        self.update_collapsed_ui(True)

        target_width = (
            self.collapsed_width
            if self.is_collapsed
            else self.expanded_width
        )

        self.width_animation.setStartValue(self.width())
        self.width_animation.setEndValue(target_width)
        self.width_animation.start()

    def finish_animation(self):

        self.update_collapsed_ui(self.is_collapsed)

    def update_collapsed_ui(self, collapsed):

        self.brand_text.setVisible(not collapsed)
        self.workspace_label.setVisible(not collapsed)
        self.management_label.setVisible(not collapsed)
        self.profile_text.setVisible(not collapsed)

        for button in self.all_buttons:

            button.setText(
                "" if collapsed
                else button.property("fullText")
            )

            button.setProperty("collapsed", collapsed)

            self.refresh_style(button)

        self.toggle_btn.setText(
            "" if collapsed else "Collapse sidebar"
        )

        self.toggle_btn.setToolTip(
            "Expand sidebar"
            if self.is_collapsed
            else "Collapse sidebar"
        )

        icon_name = (
            "expand" if self.is_collapsed else "collapse"
        )

        self.toggle_btn.setIcon(
            QIcon(self.create_icon(icon_name, "#94A3B8"))
        )

        self.toggle_btn.setProperty("collapsed", collapsed)
        self.refresh_style(self.toggle_btn)

    def refresh_style(self, widget):

        widget.style().unpolish(widget)
        widget.style().polish(widget)
        widget.update()

    # ==========================================
    # CUSTOM ICONS
    # ==========================================

    def create_nexus_logo(self, size=38):

        pixmap = QPixmap(size * 3, size * 3)
        pixmap.setDevicePixelRatio(3)
        pixmap.fill(Qt.GlobalColor.transparent)

        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.scale(size / 52, size / 52)

        gradient = QLinearGradient(0, 0, 52, 52)
        gradient.setColorAt(0, QColor(ACCENT))
        gradient.setColorAt(1, QColor(PRIMARY))

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(gradient)

        painter.drawRoundedRect(
            QRectF(0, 0, 52, 52), 13, 13
        )

        points = [
            QPointF(14, 13),
            QPointF(38, 13),
            QPointF(14, 39),
            QPointF(38, 39)
        ]

        pen = QPen(QColor("white"))
        pen.setWidthF(2.2)
        painter.setPen(pen)

        connections = [
            (0, 2),
            (0, 3),
            (1, 3),
            (0, 1),
            (2, 3)
        ]

        for start, end in connections:
            painter.drawLine(points[start], points[end])

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor("white"))

        for point in points:
            painter.drawEllipse(point, 3.5, 3.5)

        painter.end()

        return pixmap

    def create_icon(self, icon_type, color, size=20):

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

        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)

        painter.setPen(pen)

        # Nexus network logo
        if icon_type == "logo":

            painter.drawLine(6, 6, 18, 6)
            painter.drawLine(6, 6, 12, 18)
            painter.drawLine(18, 6, 12, 18)

            painter.setBrush(QColor(color))

            painter.drawEllipse(3, 3, 6, 6)
            painter.drawEllipse(15, 3, 6, 6)
            painter.drawEllipse(9, 15, 6, 6)

        elif icon_type == "dashboard":

            painter.drawRoundedRect(3, 3, 7, 7, 1, 1)
            painter.drawRoundedRect(14, 3, 7, 7, 1, 1)
            painter.drawRoundedRect(3, 14, 7, 7, 1, 1)
            painter.drawRoundedRect(14, 14, 7, 7, 1, 1)

        elif icon_type == "folder":

            painter.drawLine(3, 6, 9, 6)
            painter.drawLine(9, 6, 12, 9)
            painter.drawLine(12, 9, 21, 9)
            painter.drawLine(21, 9, 21, 20)
            painter.drawLine(21, 20, 3, 20)
            painter.drawLine(3, 20, 3, 6)

        elif icon_type == "users":

            painter.drawEllipse(5, 3, 7, 7)
            painter.drawEllipse(15, 5, 5, 5)
            painter.drawArc(2, 12, 13, 10, 0, 180 * 16)
            painter.drawArc(13, 12, 9, 10, 0, 180 * 16)

        elif icon_type == "calendar":

            painter.drawRoundedRect(3, 5, 18, 16, 2, 2)
            painter.drawLine(3, 10, 21, 10)
            painter.drawLine(8, 3, 8, 7)
            painter.drawLine(16, 3, 16, 7)
            painter.drawLine(8, 15, 11, 18)
            painter.drawLine(11, 18, 16, 13)

        elif icon_type == "shield":

            painter.drawLine(12, 3, 21, 7)
            painter.drawLine(21, 7, 19, 16)
            painter.drawLine(19, 16, 12, 22)
            painter.drawLine(12, 22, 5, 16)
            painter.drawLine(5, 16, 3, 7)
            painter.drawLine(3, 7, 12, 3)

        elif icon_type == "logout":

            painter.drawLine(10, 3, 4, 3)
            painter.drawLine(4, 3, 4, 21)
            painter.drawLine(4, 21, 10, 21)

            painter.drawLine(9, 12, 21, 12)
            painter.drawLine(16, 7, 21, 12)
            painter.drawLine(21, 12, 16, 17)

        elif icon_type == "collapse":

            painter.drawRoundedRect(3, 4, 18, 16, 2, 2)
            painter.drawLine(9, 4, 9, 20)
            painter.drawLine(16, 8, 12, 12)
            painter.drawLine(12, 12, 16, 16)

        elif icon_type == "expand":

            painter.drawRoundedRect(3, 4, 18, 16, 2, 2)
            painter.drawLine(9, 4, 9, 20)
            painter.drawLine(12, 8, 16, 12)
            painter.drawLine(16, 12, 12, 16)

        painter.end()

        return pixmap

    # ==========================================
    # STYLESHEET
    # ==========================================

    def apply_styles(self):

        self.setStyleSheet(f"""

            QFrame#sidebar {{
                background-color: {SIDEBAR};
                border: none;
            }}

            QWidget {{
                background-color: transparent;
            }}

            QLabel {{
                color: #CBD5E1;
                border: none;
                background-color: transparent;
            }}

            QLabel#logoIcon {{
                background-color: transparent;
                border-radius: 10px;
            }}

            QLabel#brandTitle {{
                color: #FFFFFF;
                font-size: 17px;
                font-weight: 700;
            }}

            QLabel#brandSubtitle {{
                color: {ACCENT};
                font-weight: 600;
                font-size: 11px;
            }}

            QLabel#sectionLabel {{
                color: #64748B;
                font-size: 10px;
                font-weight: 700;
                padding: 6px 8px;
            }}

            QFrame#sidebarSeparator {{
                background-color: #334155;
                border: none;
            }}

            QPushButton#sidebarButton {{
                background-color: transparent;
                color: #CBD5E1;
                border: 1px solid transparent;
                border-left: 3px solid transparent;
                border-radius: 8px;
                text-align: left;
                padding: 0px 9px;
                font-size: 13px;
                font-weight: 500;
            }}

            QPushButton#sidebarButton:hover {{
                background-color: #1E293B;
                color: #FFFFFF;
            }}

            QPushButton#sidebarButton:pressed {{
                background-color: #334155;
            }}

            QPushButton#sidebarButton[active="true"] {{
                background-color: #312E81;
                color: #FFFFFF;
                border-left: 3px solid #818CF8;
                font-weight: 600;
            }}

            QPushButton#sidebarButton[active="true"]:hover {{
                background-color: #3730A3;
            }}

            QPushButton#sidebarButton[collapsed="true"] {{
                text-align: center;
                padding: 0px;
            }}

            QPushButton#toggleButton {{
                background-color: transparent;
                color: #94A3B8;
                border: 1px solid transparent;
                border-radius: 7px;
                text-align: left;
                padding: 0px 8px;
                font-size: 11px;
            }}

            QPushButton#toggleButton:hover {{
                background-color: #1E293B;
                color: #FFFFFF;
            }}

            QPushButton#toggleButton[collapsed="true"] {{
                text-align: center;
                padding: 0px;
            }}

            QFrame#profileCard {{
                background-color: #1E293B;
                border: 1px solid #334155;
                border-radius: 9px;
            }}

            QFrame#profileCard:hover,
            QFrame#profileCard:focus,
            QFrame#profileCard[open="true"] {{
                background-color: #334155;
                border: 1px solid #64748B;
            }}

            QLabel#avatar {{
                background-color: #312E81;
                color: #C7D2FE;
                border-radius: 17px;
                font-size: 14px;
                font-weight: 700;
            }}

            QLabel#avatar[admin="true"] {{
                background-color: #581C87;
                color: #E9D5FF;
            }}

            QLabel#profileName {{
                color: #FFFFFF;
                font-size: 12px;
                font-weight: 600;
            }}

            QLabel#profileRole {{
                color: #94A3B8;
                font-size: 10px;
            }}

            QPushButton#logoutButton {{
                background-color: transparent;
                color: #F87171;
                border: 1px solid transparent;
                border-radius: 8px;
                text-align: left;
                padding: 0px 12px;
                font-size: 13px;
                font-weight: 600;
            }}

            QPushButton#logoutButton:hover {{
                background-color: #450A0A;
                border: 1px solid #7F1D1D;
                color: #FCA5A5;
            }}

            QPushButton#logoutButton:pressed {{
                background-color: #7F1D1D;
            }}

            QPushButton#logoutButton[collapsed="true"] {{
                text-align: center;
                padding: 0px;
            }}

        """)
