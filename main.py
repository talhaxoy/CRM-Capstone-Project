import sys

from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QStackedWidget
)

from styles import MAIN_STYLE
from components.sidebar import Sidebar
from components.header import Header

# Import all pages
from pages.login import LoginPage
from pages.preferences import PreferencesPage
from pages.preferences_admin import AdminPreferencesPage
from pages.applications import ApplicationsPage
from pages.mentor_interview import MentorInterviewPage
from pages.interviews import InterviewsPage
from pages.admin import AdminPage


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Nexus CRM")
        self.setMinimumSize(900, 600)
        self.setStyleSheet(MAIN_STYLE)

        # Temporary user role
        self.is_admin = False
        self.is_logged_in = False

        self.setup_ui()
        self.show_page("login")

    def setup_ui(self):

        # Main layout
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        self.main_layout = QHBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        # Sidebar
        self.sidebar = Sidebar()
        self.main_layout.addWidget(self.sidebar)

        # Content area
        self.content_widget = QWidget()
        self.content_layout = QVBoxLayout(self.content_widget)

        # Header
        self.header = Header()
        self.content_layout.addWidget(self.header)

        # Page container
        self.stack = QStackedWidget()
        self.content_layout.addWidget(self.stack)

        self.main_layout.addWidget(self.content_widget)

        # Create page objects
        self.pages = {
            "login": LoginPage(self),
            "preferences": PreferencesPage(self),
            "preferences_admin": AdminPreferencesPage(self),
            "applications": ApplicationsPage(self),
            "mentor_interview": MentorInterviewPage(self),
            "interviews": InterviewsPage(self),
            "admin": AdminPage(self)
        }

        # Add all pages to the stack
        for page in self.pages.values():
            self.stack.addWidget(page)

        # Connect sidebar buttons
        self.sidebar.preferences_btn.clicked.connect(
            self.show_preferences
        )

        self.sidebar.applications_btn.clicked.connect(
            lambda: self.show_page("applications")
        )

        self.sidebar.mentor_btn.clicked.connect(
            lambda: self.show_page("mentor_interview")
        )

        self.sidebar.interviews_btn.clicked.connect(
            lambda: self.show_page("interviews")
        )

        self.sidebar.admin_btn.clicked.connect(
            lambda: self.show_page("admin")
        )

        self.sidebar.logout_btn.clicked.connect(
            self.logout
        )

    # Navigate between pages
    def show_page(self, page_name):

        if page_name not in self.pages:
            return

        # Prevent access without login
        if page_name != "login" and not self.is_logged_in:
            return

        # Prevent regular users from opening admin pages
        if page_name in ("admin", "preferences_admin"):
            if not self.is_admin:
                return

        self.stack.setCurrentWidget(self.pages[page_name])

        # Update header
        title = page_name.replace("_", " ").title()
        self.header.set_title(title)
        self.header.set_role(self.is_admin)

        # Update sidebar
        self.sidebar.set_role(self.is_admin)
        self.sidebar.set_active_page(page_name)

        # Hide sidebar and header on login page
        self.sidebar.setVisible(page_name != "login")
        self.header.setVisible(page_name != "login")
    def show_preferences(self):

        if self.is_admin:
            self.show_page("preferences_admin")
        else:
            self.show_page("preferences")

    # Logout
    def logout(self):
        self.is_admin = False
        self.is_logged_in = False
        self.pages["login"].reset_form()
        self.show_page("login")


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = MainWindow()

    screen = window.screen().availableGeometry()

    width = int(screen.width() * 0.85)
    height = int(screen.height() * 0.85)

    window.resize(width, height)

    x = screen.x() + (screen.width() - window.width()) // 2
    y = screen.y() + (screen.height() - window.height()) // 2

    window.move(x, y)
    window.show()

    sys.exit(app.exec())