from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel


class AdminPreferencesPage(QWidget):

    def __init__(self, controller):
        super().__init__()

        self.controller = controller
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Admin Preferences Page"))