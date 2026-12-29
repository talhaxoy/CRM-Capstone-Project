from PyQt6.QtWidgets import QWidget, QHeaderView, QTableWidgetItem
from pages.ui_admin import Ui_Form
ADMIN_COLOR = "#4F46E5"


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
        table = self.ui.event_table
        table.setColumnCount(4)
        table.setHorizontalHeaderLabels(
            ["Event", "Start Time", "Participant Email", "Organizer Email"]
        )
        table.horizontalHeader().setSectionResizeMode(
            
            QHeaderView.ResizeMode.Stretch
        )
        table.verticalHeader().hide()
        self.ui.event_btn.clicked.connect(self.show_events)
        self.setStyleSheet(f"""
            QLabel {{
                font-size: 28px;
                font-weight: bold;
            }}
            QPushButton {{
                background-color: {ADMIN_COLOR};
                color: white;
                border-radius: 8px;
                padding: 12px;
            }}
                        QPushButton:hover {{
                background-color: #4338CA;
            }}
            QPushButton:pressed {{
                background-color: #3730A3;
            }}
            QTableWidget {{
                background-color: white;
                border: 1px solid #E2E8F0;
            }}
                        QHeaderView::section {{
                background-color: #E2E8F0;
                color: #0F172A;
                border: none;
                padding: 8px;
                font-weight: bold;
            }}
        """)
    def show_events(self):
        # Sample data, Google Calendar comes later
        events = [
            ["Mentor Meeting", "2027-01-05 14:00", "student1@example.com", "admin@example.com"],
            ["Interview", "2027-01-06 10:30", "student2@example.com", "admin@example.com"],
        ]

        table = self.ui.event_table
        table.setRowCount(len(events))

        for row, event in enumerate(events):
            for column, text in enumerate(event):
                table.setItem(row, column, QTableWidgetItem(text))