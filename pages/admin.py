from PyQt6.QtWidgets import QWidget
from pages.ui_admin import Ui_Form


class AdminPage(QWidget):

    def __init__(self, controller):
        super().__init__()

        self.controller = controller
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.ui.exit_btn.clicked.connect(self.controller.close)
        self.ui.return_btn.clicked.connect(
            lambda: self.controller.show_page("preferences_admin")
        )