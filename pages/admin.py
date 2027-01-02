from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QPushButton,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget
)

from pages.ui_admin import Ui_Form
from PyQt6.QtGui import QIcon, QPainter, QPen, QColor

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
        table.setShowGrid(False)
        table.setEditTriggers(table.EditTrigger.NoEditTriggers)
        table.setShowGrid(False)
        table.setAlternatingRowColors(True)
        table.setEditTriggers(table.EditTrigger.NoEditTriggers)
        self.ui.event_btn.clicked.connect(self.show_events)

        # Title and subtitle on the left, return button on the right
        subtitle = QLabel("Manage emails and event records.")
        subtitle.setObjectName("subtitle")

        text_layout = QVBoxLayout()
        text_layout.setSpacing(4)
        text_layout.addWidget(self.ui.pageTitle)
        text_layout.addWidget(subtitle)

        title_layout = QHBoxLayout()
        title_layout.addLayout(text_layout)
        title_layout.addStretch()
        title_layout.addWidget(self.ui.return_btn)
        self.ui.verticalLayout.insertLayout(0, title_layout)

        # White card that holds the buttons and the table
        self.frame = QFrame()
        self.frame.setObjectName("pageFrame")

        frame_layout = QVBoxLayout(self.frame)
        frame_layout.setContentsMargins(20, 20, 20, 20)
        frame_layout.setSpacing(14)
        self.ui.verticalLayout.removeItem(self.ui.horizontalLayout)
        frame_layout.addLayout(self.ui.horizontalLayout)
        frame_layout.addWidget(table, 1)
        self.ui.verticalLayout.insertWidget(1, self.frame, 1)

        for button in self.findChildren(QPushButton):
            button.setCursor(Qt.CursorShape.PointingHandCursor)

        # Space around the page
        self.ui.verticalLayout.setContentsMargins(24, 8, 24, 12)
        self.ui.verticalLayout.setSpacing(16)

        # Small buttons instead of full width
        self.ui.mail_btn.setMinimumWidth(160)
        # Button icons
        create_icon = self.controller.header.create_icon
        
        self.ui.event_btn.setIcon(QIcon(create_icon("calendar", ADMIN_COLOR, 18)))
        self.ui.event_btn.setMinimumWidth(160)
        self.ui.exit_btn.setIcon(QIcon(create_icon("logout", ADMIN_COLOR, 18)))

        # Mail icon: draw an envelope on an empty icon
        mail_icon = create_icon("empty", ADMIN_COLOR, 18)
        painter = QPainter(mail_icon)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(QPen(QColor(ADMIN_COLOR), 1.4))
        painter.drawRoundedRect(2, 3, 14, 11, 2, 2)
        painter.drawLine(2, 5, 9, 10)
        painter.drawLine(9, 10, 16, 5)
        painter.end()
        self.ui.mail_btn.setIcon(QIcon(mail_icon))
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
            QFrame#pageFrame {{
                background-color: white;
                border: 1px solid #E2E8F0;
                border-top: 4px solid {ADMIN_COLOR};
                border-radius: 12px;
            }}
            QTableWidget {{
                background-color: white;
                alternate-background-color: #F8FAFC;
                selection-background-color: #EDE9FE;
                selection-color: #0F172A;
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