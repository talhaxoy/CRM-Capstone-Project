from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel


class MentorInterviewPage(QWidget):

    def __init__(self, controller):
        super().__init__()

        self.controller = controller
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Mentor Interview Page"))