from PyQt6.QtWidgets import QFrame, QVBoxLayout, QLabel, QPushButton

from styles import SIDEBAR, SIDEBAR_WIDTH
class Sidebar(QFrame):

    def __init__(self):
        super().__init__()

        self.setFixedWidth(SIDEBAR_WIDTH)
        self.setObjectName("sidebar")

        self.setup_ui()
    def setup_ui(self):

        layout = QVBoxLayout(self)

        self.logo = QLabel("Nexus CRM")

        self.preferences_btn = QPushButton("Preferences")
        self.applications_btn = QPushButton("Applications")
        self.mentor_btn = QPushButton("Mentor Interview")
        self.interviews_btn = QPushButton("Interviews")
        self.admin_btn = QPushButton("Admin")
        self.logout_btn = QPushButton("Logout")

        for button in (
            self.preferences_btn,
            self.applications_btn,
            self.mentor_btn,
            self.interviews_btn,
            self.admin_btn,
            self.logout_btn,
        ):
            button.setObjectName("sidebarButton")

        layout.addWidget(self.logo)
        layout.addWidget(self.preferences_btn)
        layout.addWidget(self.applications_btn)
        layout.addWidget(self.mentor_btn)
        layout.addWidget(self.interviews_btn)
        layout.addWidget(self.admin_btn)

        layout.addStretch()

        layout.addWidget(self.logout_btn)

        self.setStyleSheet(f"""
            QFrame#sidebar {{
                background-color: {SIDEBAR};
            }}

            QLabel {{
                color: white;
            }}

            QPushButton {{
                color: white;
            }}
        """)

    def set_active_page(self, page_name):
        active_button = {
            "preferences": self.preferences_btn,
            "preferences_admin": self.preferences_btn,
            "applications": self.applications_btn,
            "mentor_interview": self.mentor_btn,
            "interviews": self.interviews_btn,
            "admin": self.admin_btn,
        }.get(page_name)

        for button in (
            self.preferences_btn,
            self.applications_btn,
            self.mentor_btn,
            self.interviews_btn,
            self.admin_btn,
        ):
            button.setProperty("active", button is active_button)
            button.style().unpolish(button)
            button.style().polish(button)
            button.update()