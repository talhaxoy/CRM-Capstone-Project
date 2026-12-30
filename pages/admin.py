from PyQt6.QtWidgets import QWidget, QHeaderView, QTableWidgetItem, QLabel
from pages.ui_admin import Ui_Form
ADMIN_COLOR = "#7C3AED"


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
                # Short text under the title
        subtitle = QLabel("Manage emails and event records.")
        subtitle.setObjectName("subtitle")
        self.ui.verticalLayout.insertWidget(1, subtitle)       
               
               
               
                # Space around the page
        self.ui.verticalLayout.setContentsMargins(24, 8, 24, 12)
        self.ui.verticalLayout.setSpacing(16)

        # Small buttons instead of full width
        self.ui.mail_btn.setMinimumWidth(160)
        self.ui.event_btn.setMinimumWidth(160)
        self.ui.exit_btn.setMinimumWidth(160)
        self.ui.horizontalLayout.addStretch()
        self.ui.horizontalLayout_2.addStretch()
        
        self.setStyleSheet(f"""
            QLabel#pageTitle {{
                font-size: 28px;
                font-weight: bold;
                color: {ADMIN_COLOR};
            }}
                        QLabel#subtitle {{
                color: #64748B;
            }}
            QPushButton {{
                background-color: #F5F3FF;
                color: {ADMIN_COLOR};
                border: 1px solid #C4B5FD;
                border-radius: 8px;
                padding: 12px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: #EDE9FE;
            }}
            QPushButton:pressed {{
                background-color: #DDD6FE;
            }}
            QTableWidget {{
                background-color: white;
                border: 1px solid #E2E8F0;
            }}
                QHeaderView::section {{
                background-color: #F5F3FF;
                color: {ADMIN_COLOR};
                border: none;
                border-bottom: 2px solid #C4B5FD;
                padding: 10px;
                font-weight: bold;
            }}
            QPushButton#return_btn, QPushButton#exit_btn {{
                background-color: white;
                color: #0F172A;
                border: 1px solid #E2E8F0;
                font-weight: bold;
            }}
            QPushButton#return_btn:hover, QPushButton#exit_btn:hover {{
                background-color: #F5F3FF;
                border-color: #C4B5FD;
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