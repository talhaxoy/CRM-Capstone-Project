from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel


class Header(QFrame):

    def __init__(self):
        super().__init__()

        self.setFixedHeight(65)
        self.setup_ui()

    def setup_ui(self):

        layout = QHBoxLayout(self)

        self.title = QLabel("Preferences")

        layout.addWidget(self.title)
        layout.addStretch()

    def set_title(self, title):
        self.title.setText(title)