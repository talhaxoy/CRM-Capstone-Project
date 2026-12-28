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