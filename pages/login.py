
from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QComboBox,
    QFrame
)

from PyQt6.QtCore import Qt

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


class LoginPage(QWidget):

    def __init__(self, controller):
        super().__init__()

        self.controller = controller
        self.setup_ui()

    def setup_ui(self):

        # Main layout
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Left branding panel
        brand_panel = QFrame()
        brand_panel.setObjectName("brandPanel")

        brand_layout = QVBoxLayout(brand_panel)
        brand_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        logo = QLabel("NEXUS CRM")
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo.setStyleSheet("""
            color: white;
            font-size: 34px;
            font-weight: bold;
        """)

        slogan = QLabel("Manage. Connect. Grow.")
        slogan.setAlignment(Qt.AlignmentFlag.AlignCenter)
        slogan.setStyleSheet(f"""
            color: {ACCENT};
            font-size: 16px;
        """)

        brand_layout.addWidget(logo)
        brand_layout.addWidget(slogan)

        brand_panel.setStyleSheet(f"""
            QFrame#brandPanel {{
                background-color: {SIDEBAR};
            }}
        """)

        # Right login area
        login_area = QWidget()
        login_area.setStyleSheet(
            f"background-color: {BACKGROUND};"
        )

        login_layout = QVBoxLayout(login_area)
        login_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Login card
        login_card = QFrame()
        login_card.setObjectName("loginCard")
        login_card.setFixedWidth(380)

        card_layout = QVBoxLayout(login_card)
        card_layout.setContentsMargins(30, 30, 30, 30)
        card_layout.setSpacing(12)

        # Title
        title = QLabel("Welcome back")
        title.setStyleSheet(f"""
            font-size: 26px;
            font-weight: bold;
            color: {TEXT};
        """)

        subtitle = QLabel("Sign in to your Nexus CRM workspace")
        subtitle.setStyleSheet(f"color: {SECONDARY_TEXT};")
        subtitle.setWordWrap(True)

        # Username
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter your username")

        # Password
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter your password")
        self.password_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        # Role selection
        self.role_input = QComboBox()
        self.role_input.addItems(["User", "Admin"])

        # Login button
        self.login_btn = QPushButton("Sign In")
        self.login_btn.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        # Error message
        self.error_label = QLabel("")
        self.error_label.setStyleSheet("color: #DC2626;")
        self.error_label.setWordWrap(True)

        # Add widgets to the card
        card_layout.addWidget(title)
        card_layout.addWidget(subtitle)
        card_layout.addSpacing(15)

        card_layout.addWidget(QLabel("Username"))
        card_layout.addWidget(self.username_input)

        card_layout.addWidget(QLabel("Password"))
        card_layout.addWidget(self.password_input)

        card_layout.addWidget(QLabel("Role"))
        card_layout.addWidget(self.role_input)

        card_layout.addSpacing(10)
        card_layout.addWidget(self.login_btn)
        card_layout.addWidget(self.error_label)

        # Card styling
        login_card.setStyleSheet(f"""
            QFrame#loginCard {{
                background-color: {CARD};
                border: 1px solid {BORDER};
                border-radius: 12px;
            }}

            QLabel {{
                background-color: transparent;
            }}

            QLineEdit, QComboBox {{
                background-color: {CARD};
                border: 1px solid {BORDER};
                border-radius: {BORDER_RADIUS}px;
                padding: 10px;
                min-height: 22px;
                color: {TEXT};
            }}

            QLineEdit:focus, QComboBox:focus {{
                border: 1px solid {PRIMARY};
            }}

            QPushButton {{
                background-color: {PRIMARY};
                color: white;
                border: none;
                border-radius: {BORDER_RADIUS}px;
                min-height: 42px;
                font-weight: bold;
            }}

            QPushButton:hover {{
                background-color: {ACCENT};
            }}
        """)

        login_layout.addWidget(login_card)

        main_layout.addWidget(brand_panel, 2)
        main_layout.addWidget(login_area, 3)
        self.login_btn.clicked.connect(self.handle_login)


    def handle_login(self):

        username = self.username_input.text().strip()
        password = self.password_input.text()
        role = self.role_input.currentText()

        if not username or not password.strip():
            self.error_label.setText(
                "Please enter your username and password."
            )
            return

        self.error_label.clear()

        self.controller.is_admin = (role == "Admin")
        self.controller.is_logged_in = True
        self.controller.show_preferences()

        self.password_input.clear()

    def reset_form(self):

        self.username_input.clear()
        self.password_input.clear()
        self.role_input.setCurrentIndex(0)
        self.error_label.clear()
