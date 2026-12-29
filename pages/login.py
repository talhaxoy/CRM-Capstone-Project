
from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QFrame,
    QButtonGroup,
    QGraphicsDropShadowEffect,
    QSizePolicy
)

from PyQt6.QtCore import (
    Qt,
    QRectF,
    QPointF,
    QSize,
    QVariantAnimation,
    QEasingCurve
)

from PyQt6.QtGui import (
    QColor,
    QPainter,
    QPen,
    QPixmap,
    QIcon,
    QLinearGradient,
    QRadialGradient,
    QPainterPath
)

from styles import (
    SIDEBAR,
    PRIMARY,
    ACCENT,
    BACKGROUND,
    CARD,
    BORDER,
    TEXT,
    SECONDARY_TEXT,
    BORDER_RADIUS
)


# ==================================================
# CUSTOM ICONS
# ==================================================

def create_icon(name, color=SECONDARY_TEXT, size=24):

    pixmap = QPixmap(size, size)
    pixmap.fill(Qt.GlobalColor.transparent)

    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.scale(size / 24, size / 24)

    pen = QPen(QColor(color))
    pen.setWidthF(1.7)
    pen.setCapStyle(Qt.PenCapStyle.RoundCap)
    pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)

    painter.setPen(pen)

    if name == "user":

        painter.drawEllipse(QRectF(8, 3, 8, 8))

        path = QPainterPath()
        path.moveTo(4, 21)
        path.lineTo(4, 18)
        path.quadTo(4, 13, 12, 13)
        path.quadTo(20, 13, 20, 18)
        path.lineTo(20, 21)

        painter.drawPath(path)

    elif name == "lock":

        painter.drawRoundedRect(
            QRectF(5, 10, 14, 11), 2, 2
        )

        painter.drawArc(
            QRectF(8, 3, 8, 12),
            0,
            180 * 16
        )

        painter.drawLine(
            QPointF(12, 14),
            QPointF(12, 17)
        )

    elif name in ("eye", "eye_off"):

        path = QPainterPath()
        path.moveTo(2, 12)
        path.quadTo(12, 0, 22, 12)
        path.quadTo(12, 24, 2, 12)

        painter.drawPath(path)
        painter.drawEllipse(QRectF(9, 9, 6, 6))

        if name == "eye_off":
            painter.drawLine(
                QPointF(3, 3),
                QPointF(21, 21)
            )

    elif name == "shield":

        path = QPainterPath()
        path.moveTo(12, 2)
        path.lineTo(21, 6)
        path.lineTo(20, 13)
        path.quadTo(19, 18, 12, 22)
        path.quadTo(5, 18, 4, 13)
        path.lineTo(3, 6)
        path.closeSubpath()

        painter.drawPath(path)

        painter.drawLine(
            QPointF(8, 12),
            QPointF(11, 15)
        )

        painter.drawLine(
            QPointF(11, 15),
            QPointF(16, 9)
        )

    elif name == "arrow":

        painter.drawLine(
            QPointF(4, 12),
            QPointF(20, 12)
        )

        painter.drawLine(
            QPointF(14, 6),
            QPointF(20, 12)
        )

        painter.drawLine(
            QPointF(20, 12),
            QPointF(14, 18)
        )

    painter.end()

    return QIcon(pixmap)


# ==================================================
# CUSTOM NEXUS LOGO
# ==================================================

def create_nexus_logo(size=52):

    pixmap = QPixmap(size, size)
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


# ==================================================
# BRANDING PANEL
# ==================================================

class BrandPanel(QWidget):

    def __init__(self):
        super().__init__()

        self.setMinimumWidth(300)

        self.setup_ui()

    def setup_ui(self):

        layout = QVBoxLayout(self)
        layout.setContentsMargins(36, 36, 36, 30)
        layout.setSpacing(0)

        # Nexus logo and brand name
        brand_row = QHBoxLayout()
        brand_row.setSpacing(12)

        logo = QLabel()
        logo.setPixmap(create_nexus_logo())
        logo.setFixedSize(52, 52)

        brand_text_layout = QVBoxLayout()
        brand_text_layout.setSpacing(0)

        brand_name = QLabel("NEXUS")
        brand_name.setStyleSheet("""
            color: white;
            font-size: 24px;
            font-weight: 700;
            letter-spacing: 3px;
            background: transparent;
        """)

        brand_type = QLabel("C R M")
        brand_type.setStyleSheet(f"""
            color: {ACCENT};
            font-size: 11px;
            font-weight: 600;
            background: transparent;
        """)

        brand_text_layout.addWidget(brand_name)
        brand_text_layout.addWidget(brand_type)

        brand_row.addWidget(logo)
        brand_row.addLayout(brand_text_layout)
        brand_row.addStretch()

        layout.addLayout(brand_row)
        layout.addStretch(2)

        # Small brand label
        tagline = QLabel("BUILT FOR BETTER CONNECTIONS")

        tagline.setStyleSheet(f"""
            color: {ACCENT};
            font-size: 10px;
            font-weight: 700;
            background: transparent;
        """)

        tagline.setWordWrap(True)

        # Main branding headline
        headline = QLabel("Connections.")

        headline.setStyleSheet("""
            color: white;
            font-size: 36px;
            font-weight: 700;
            background: transparent;
        """)

        headline.setWordWrap(True)

        accent_headline = QLabel("Made smarter.")

        accent_headline.setStyleSheet(f"""
            color: {ACCENT};
            font-size: 36px;
            font-weight: 700;
            background: transparent;
        """)

        accent_headline.setWordWrap(True)

        description = QLabel(
            "One workspace.\n"
            "Endless possibilities."
        )

        description.setStyleSheet("""
            color: #CBD5E1;
            font-size: 15px;
            background: transparent;
        """)

        description.setWordWrap(True)

        layout.addWidget(tagline)
        layout.addSpacing(15)
        layout.addWidget(headline)
        layout.addWidget(accent_headline)
        layout.addSpacing(20)
        layout.addWidget(description)

        layout.addStretch(3)

        footer = QLabel("CONNECT  /  MANAGE  /  GROW")

        footer.setStyleSheet("""
            color: #C7D2FE;
            font-size: 10px;
            font-weight: 600;
            background: transparent;
        """)

        footer.setWordWrap(True)

        layout.addWidget(footer)

    def paintEvent(self, event):

        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        width = self.width()
        height = self.height()

        # Dark navy to indigo gradient
        gradient = QLinearGradient(
            0, 0, width, height
        )

        gradient.setColorAt(0, QColor(SIDEBAR))
        gradient.setColorAt(0.55, QColor("#242052"))
        gradient.setColorAt(1, QColor(PRIMARY))

        painter.fillRect(self.rect(), gradient)

        # Soft ambient glow
        glow = QRadialGradient(
            QPointF(width * 0.85, height * 0.85),
            width * 0.85
        )

        glow.setColorAt(0, QColor(129, 140, 248, 75))
        glow.setColorAt(1, QColor(129, 140, 248, 0))

        painter.fillRect(self.rect(), glow)

        # Decorative circular outlines
        painter.setBrush(Qt.BrushStyle.NoBrush)

        circle_pen = QPen(
            QColor(165, 180, 252, 35)
        )

        circle_pen.setWidthF(1)
        painter.setPen(circle_pen)

        center = QPointF(
            width * 0.8,
            height * 0.9
        )

        for radius in (80, 125, 170, 215, 260):
            painter.drawEllipse(
                center,
                radius,
                radius
            )

        # Responsive network coordinates
        coordinates = [
            (0.02, 0.69),
            (0.22, 0.76),
            (0.46, 0.65),
            (0.70, 0.77),
            (0.98, 0.67),
            (0.12, 0.91),
            (0.43, 0.94),
            (0.92, 0.96),
            (0.98, 0.85)
        ]

        points = [
            QPointF(x * width, y * height)
            for x, y in coordinates
        ]

        connections = [
            (0, 1), (1, 2), (2, 3),
            (3, 4), (1, 5), (5, 6),
            (2, 6), (3, 6), (3, 7),
            (6, 7), (3, 8), (4, 8),
            (7, 8)
        ]

        network_pen = QPen(
            QColor(165, 180, 252, 85)
        )

        network_pen.setWidthF(1.1)
        painter.setPen(network_pen)

        for start, end in connections:
            painter.drawLine(
                points[start],
                points[end]
            )

        # Glowing network nodes
        painter.setPen(Qt.PenStyle.NoPen)

        for point in points:

            painter.setBrush(
                QColor(129, 140, 248, 35)
            )

            painter.drawEllipse(point, 11, 11)

            painter.setBrush(
                QColor(199, 210, 254, 200)
            )

            painter.drawEllipse(point, 3, 3)

        painter.end()


# ==================================================
# ANIMATED LOGIN BUTTON
# ==================================================

class AnimatedButton(QPushButton):

    def __init__(self, text):
        super().__init__(text)

        self.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        self.setFixedHeight(46)

        self.normal_color = QColor(PRIMARY)
        self.hover_color = QColor("#6366F1")
        self.current_color = self.normal_color

        self.animation = QVariantAnimation(self)
        self.animation.setDuration(180)

        self.animation.setEasingCurve(
            QEasingCurve.Type.InOutCubic
        )

        self.animation.valueChanged.connect(
            self.update_color
        )

        self.update_color(self.normal_color)

    def update_color(self, color):

        self.current_color = QColor(color)

        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {color.name()};
                color: white;
                border: none;
                border-radius: {BORDER_RADIUS}px;
                font-size: 14px;
                font-weight: 600;
                padding: 8px;
            }}

            QPushButton:pressed {{
                background-color: #4338CA;
            }}

            QPushButton:focus {{
                border: 2px solid {ACCENT};
            }}
        """)

    def animate_to(self, color):

        self.animation.stop()

        self.animation.setStartValue(
            self.current_color
        )

        self.animation.setEndValue(color)
        self.animation.start()

    def enterEvent(self, event):

        self.animate_to(self.hover_color)
        super().enterEvent(event)

    def leaveEvent(self, event):

        self.animate_to(self.normal_color)
        super().leaveEvent(event)


# ==================================================
# LOGIN PAGE
# ==================================================

class LoginPage(QWidget):

    def __init__(self, controller):
        super().__init__()

        self.controller = controller
        self.password_visible = False

        self.setup_ui()

    def setup_ui(self):

        # Main split-screen layout
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Left branding panel
        self.brand_panel = BrandPanel()

        # Right login area
        login_area = QWidget()
        login_area.setObjectName("loginArea")

        login_area.setStyleSheet(f"""
            QWidget#loginArea {{
                background-color: {BACKGROUND};
            }}
        """)

        login_layout = QVBoxLayout(login_area)
        login_layout.setContentsMargins(24, 20, 24, 20)

        login_layout.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        # Wrapper for entrance animation
        self.card_wrapper = QWidget()

        wrapper_layout = QVBoxLayout(self.card_wrapper)
        wrapper_layout.setContentsMargins(18, 18, 18, 18)
        wrapper_layout.setSpacing(0)

        # Login card
        self.login_card = QFrame()
        self.login_card.setObjectName("loginCard")

        self.login_card.setMinimumWidth(340)
        self.login_card.setMaximumWidth(440)

        self.login_card.setSizePolicy(
            QSizePolicy.Policy.Preferred,
            QSizePolicy.Policy.Preferred
        )

        card_layout = QVBoxLayout(self.login_card)
        card_layout.setContentsMargins(26, 22, 26, 22)
        card_layout.setSpacing(8)

        # Soft card shadow
        shadow = QGraphicsDropShadowEffect(
            self.login_card
        )

        shadow.setBlurRadius(35)
        shadow.setOffset(0, 8)
        shadow.setColor(QColor(15, 23, 42, 30))

        self.login_card.setGraphicsEffect(shadow)

        # Small introductory label
        eyebrow = QLabel("YOUR WORKSPACE")

        eyebrow.setStyleSheet(f"""
            color: {PRIMARY};
            font-size: 10px;
            font-weight: 700;
        """)

        # Login heading
        title = QLabel("Welcome back.")

        title.setStyleSheet(f"""
            color: {TEXT};
            font-size: 30px;
            font-weight: 700;
        """)

        subtitle = QLabel(
            "Sign in to your Nexus CRM workspace."
        )

        subtitle.setStyleSheet(f"""
            color: {SECONDARY_TEXT};
            font-size: 12px;
        """)

        subtitle.setWordWrap(True)

        # ------------------------------------------
        # ROLE SELECTION CARDS
        # ------------------------------------------

        role_layout = QHBoxLayout()
        role_layout.setSpacing(10)

        self.role_group = QButtonGroup(self)
        self.role_group.setExclusive(True)

        self.user_btn = self.create_role_button(
            "Team member",
            "user"
        )

        self.admin_btn = self.create_role_button(
            "Administrator",
            "shield"
        )

        self.role_group.addButton(self.user_btn, 0)
        self.role_group.addButton(self.admin_btn, 1)

        self.user_btn.setChecked(True)

        role_layout.addWidget(self.user_btn)
        role_layout.addWidget(self.admin_btn)

        self.role_group.buttonToggled.connect(
            self.update_role_icons
        )

        self.update_role_icons()

        # ------------------------------------------
        # USERNAME INPUT
        # ------------------------------------------

        self.username_input = QLineEdit()

        self.username_input.setPlaceholderText(
            "Enter your username"
        )

        self.username_input.setClearButtonEnabled(True)

        self.username_input.addAction(
            create_icon("user"),
            QLineEdit.ActionPosition.LeadingPosition
        )

        # ------------------------------------------
        # PASSWORD INPUT
        # ------------------------------------------

        self.password_input = QLineEdit()

        self.password_input.setPlaceholderText(
            "Enter your password"
        )

        self.password_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        self.password_input.addAction(
            create_icon("lock"),
            QLineEdit.ActionPosition.LeadingPosition
        )

        self.password_action = (
            self.password_input.addAction(
                create_icon("eye"),
                QLineEdit.ActionPosition.TrailingPosition
            )
        )

        self.password_action.setToolTip(
            "Show password"
        )

        self.password_action.triggered.connect(
            self.toggle_password
        )

        # ------------------------------------------
        # LOGIN BUTTON
        # ------------------------------------------

        self.login_btn = AnimatedButton(
            "Sign in to workspace"
        )

        self.login_btn.setIcon(
            create_icon("arrow", "white", 18)
        )

        self.login_btn.setIconSize(QSize(18, 18))

        self.login_btn.clicked.connect(
            self.handle_login
        )

        # Keyboard navigation
        self.username_input.returnPressed.connect(
            self.password_input.setFocus
        )

        self.password_input.returnPressed.connect(
            self.handle_login
        )

        # Error message
        self.error_label = QLabel("")

        self.error_label.setStyleSheet("""
            color: #DC2626;
            font-size: 12px;
            font-weight: 500;
        """)

        self.error_label.setWordWrap(True)
        self.error_label.hide()

        # Footer
        footer = QLabel(
            "NEXUS CRM  ·  Connected by design."
        )

        footer.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        footer.setStyleSheet(f"""
            color: {SECONDARY_TEXT};
            font-size: 10px;
        """)

        # ------------------------------------------
        # ADD ALL WIDGETS TO LOGIN CARD
        # ------------------------------------------

        card_layout.addWidget(eyebrow)
        card_layout.addWidget(title)
        card_layout.addWidget(subtitle)

        card_layout.addSpacing(8)

        card_layout.addWidget(
            self.create_field_label("Sign in as")
        )

        card_layout.addLayout(role_layout)

        card_layout.addSpacing(4)

        card_layout.addWidget(
            self.create_field_label("Username")
        )

        card_layout.addWidget(self.username_input)

        card_layout.addWidget(
            self.create_field_label("Password")
        )

        card_layout.addWidget(self.password_input)

        card_layout.addSpacing(8)
        card_layout.addWidget(self.login_btn)
        card_layout.addWidget(self.error_label)

        card_layout.addSpacing(6)
        card_layout.addWidget(footer)

        # ------------------------------------------
        # CARD STYLING
        # ------------------------------------------

        self.login_card.setStyleSheet(f"""
            QFrame#loginCard {{
                background-color: {CARD};
                border: 1px solid {BORDER};
                border-radius: 16px;
            }}

            QLabel {{
                background-color: transparent;
            }}

            QLineEdit {{
                background-color: {BACKGROUND};
                color: {TEXT};
                border: 1px solid {BORDER};
                border-radius: {BORDER_RADIUS}px;
                padding: 8px;
                min-height: 24px;
                font-size: 13px;
                selection-background-color: {PRIMARY};
            }}

            QLineEdit:hover {{
                border: 1px solid {ACCENT};
            }}

            QLineEdit:focus {{
                background-color: {CARD};
                border: 1px solid {PRIMARY};
            }}

            QPushButton#roleButton {{
                background-color: {CARD};
                color: {SECONDARY_TEXT};
                border: 1px solid {BORDER};
                border-radius: 10px;
                font-size: 12px;
                font-weight: 600;
                padding: 8px;
                text-align: center;
            }}

            QPushButton#roleButton:hover {{
                background-color: #F5F3FF;
                border: 1px solid {ACCENT};
            }}

            QPushButton#roleButton:checked {{
                background-color: #EEF2FF;
                color: {PRIMARY};
                border: 1px solid {PRIMARY};
            }}

            QPushButton#roleButton:focus {{
                border: 2px solid {ACCENT};
            }}
        """)

        wrapper_layout.addWidget(self.login_card)
        login_layout.addWidget(self.card_wrapper)

        main_layout.addWidget(self.brand_panel, 5)
        main_layout.addWidget(login_area, 6)


    # ==================================================
    # HELPER METHODS
    # ==================================================

    def create_field_label(self, text):

        label = QLabel(text)

        label.setStyleSheet(f"""
            color: {TEXT};
            font-size: 12px;
            font-weight: 600;
        """)

        return label

    def create_role_button(self, text, icon_name):

        button = QPushButton(text)

        button.setObjectName("roleButton")
        button.setCheckable(True)
        button.setFixedHeight(58)

        button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        button.setIcon(
            create_icon(icon_name)
        )

        button.setIconSize(QSize(20, 20))

        button.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Fixed
        )

        return button

    def update_role_icons(self, *args):

        user_color = (
            PRIMARY
            if self.user_btn.isChecked()
            else SECONDARY_TEXT
        )

        admin_color = (
            PRIMARY
            if self.admin_btn.isChecked()
            else SECONDARY_TEXT
        )

        self.user_btn.setIcon(
            create_icon("user", user_color)
        )

        self.admin_btn.setIcon(
            create_icon("shield", admin_color)
        )

    def toggle_password(self):

        self.password_visible = (
            not self.password_visible
        )

        if self.password_visible:

            self.password_input.setEchoMode(
                QLineEdit.EchoMode.Normal
            )

            self.password_action.setIcon(
                create_icon("eye_off")
            )

            self.password_action.setToolTip(
                "Hide password"
            )

        else:

            self.password_input.setEchoMode(
                QLineEdit.EchoMode.Password
            )

            self.password_action.setIcon(
                create_icon("eye")
            )

            self.password_action.setToolTip(
                "Show password"
            )

    

    # ==================================================
    # LOGIN LOGIC
    # ==================================================

    def handle_login(self):

        username = self.username_input.text().strip()
        password = self.password_input.text()

        role = (
            "Admin"
            if self.admin_btn.isChecked()
            else "User"
        )

        # Validate input fields
        if not username or not password.strip():

            self.error_label.setText(
                "Please enter your username and password."
            )

            self.error_label.show()

            if not username:
                self.username_input.setFocus()
            else:
                self.password_input.setFocus()

            return

        self.error_label.clear()
        self.error_label.hide()

        # Temporary UI-only authentication
        self.controller.is_admin = (role == "Admin")
        self.controller.is_logged_in = True

        # Preserve existing navigation
        self.controller.show_preferences()

        self.password_input.clear()

    # ==================================================
    # RESET LOGIN FORM AFTER LOGOUT
    # ==================================================

    def reset_form(self):

        self.username_input.clear()
        self.password_input.clear()

        # Reset selected role
        self.user_btn.setChecked(True)

        # Hide password again
        self.password_visible = False

        self.password_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        self.password_action.setIcon(
            create_icon("eye")
        )

        self.password_action.setToolTip(
            "Show password"
        )

        self.error_label.clear()
        self.error_label.hide()
