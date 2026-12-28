from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel


class PreferencesPage(QWidget):

    def __init__(self, controller):
        super().__init__()

        self.controller = controller
        self.setup_ui()

    def setup_ui(self):

        layout = QVBoxLayout(self)

        title = QLabel("Preferences Page")

        layout.addWidget(title)