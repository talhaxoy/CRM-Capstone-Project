from pathlib import Path

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QComboBox,
    QFrame,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QPushButton,
    QTableWidget,
    QVBoxLayout,
    QWidget
)

from styles import (
    BACKGROUND,
    BORDER,
    BORDER_RADIUS,
    BUTTON_HEIGHT,
    CARD,
    SECONDARY_TEXT,
    TEXT
)

# Accent colors of this page (orange)
ACCENT = "#C2410C"
ACCENT_HOVER = "#EA580C"
ACCENT_PRESSED = "#9A3412"
ACCENT_LIGHT = "#FFF7ED"
ACCENT_BORDER = "#FDBA74"

# Arrow icon of the category list
ARROW_ICON = (
    Path(__file__).parent.parent / "assets" / "icons" / "chevron_down.svg"
).as_posix()


class MentorInterviewPage(QWidget):

    def __init__(self, controller):
        super().__init__()

        self.controller = controller
        self.setup_ui()
        self.apply_styles()

    def setup_ui(self):

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 8, 24, 12)
        layout.setSpacing(16)

        layout.addLayout(self.create_title_area())

        # The frame holds all the elements of the page
        self.frame = QFrame()
        self.frame.setObjectName("pageFrame")

        frame_layout = QVBoxLayout(self.frame)
        frame_layout.setContentsMargins(20, 20, 20, 20)
        frame_layout.setSpacing(14)

        frame_layout.addLayout(self.create_search_area())
        frame_layout.addLayout(self.create_filter_area())
        frame_layout.addWidget(self.create_table(), 1)

        layout.addWidget(self.frame, 1)

        for button in self.findChildren(QPushButton):
            button.setCursor(Qt.CursorShape.PointingHandCursor)

    def create_title_area(self):

        title = QLabel("Mentor Interview")
        title.setObjectName("pageTitle")

        subtitle = QLabel("Review mentor and applicant conversations.")
        subtitle.setObjectName("subtitle")

        text_layout = QVBoxLayout()
        text_layout.setSpacing(4)
        text_layout.addWidget(title)
        text_layout.addWidget(subtitle)

        self.return_btn = QPushButton("Return to Preferences Screen")
        self.return_btn.setObjectName("returnButton")
        self.return_btn.setFixedHeight(BUTTON_HEIGHT)

        # Opens the admin or the regular preferences page according to the role
        self.return_btn.clicked.connect(self.controller.show_preferences)

        title_layout = QHBoxLayout()
        title_layout.addLayout(text_layout)
        title_layout.addStretch()
        title_layout.addWidget(self.return_btn)

        return title_layout

    def create_search_area(self):

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search conversations...")
        self.search_input.setClearButtonEnabled(True)
        self.search_input.setFixedHeight(BUTTON_HEIGHT)

        # The search logic will be added in the coming weeks
        self.search_btn = QPushButton("Search")
        self.search_btn.setObjectName("primaryButton")
        self.search_btn.setFixedHeight(BUTTON_HEIGHT)
        self.search_btn.setMinimumWidth(120)

        search_layout = QHBoxLayout()
        search_layout.setSpacing(12)
        search_layout.addWidget(self.search_input, 1)
        search_layout.addWidget(self.search_btn)

        return search_layout

    def create_filter_area(self):

        self.all_conversations_btn = QPushButton("All Conversations")
        self.all_conversations_btn.setObjectName("secondaryButton")
        self.all_conversations_btn.setFixedHeight(BUTTON_HEIGHT)

        # Example categories, they will be replaced with the real data later
        self.category_combo = QComboBox()
        self.category_combo.addItems([
            "All Categories",
            "Scheduled",
            "Completed",
            "Cancelled"
        ])
        self.category_combo.setFixedHeight(BUTTON_HEIGHT)
        self.category_combo.setMinimumWidth(220)

        filter_layout = QHBoxLayout()
        filter_layout.setSpacing(12)
        filter_layout.addWidget(self.all_conversations_btn)
        filter_layout.addWidget(self.category_combo)
        filter_layout.addStretch()

        return filter_layout

    def create_table(self):

        headers = ["Date", "Applicant", "Mentor", "Category", "Notes"]

        self.table = QTableWidget(0, len(headers))
        self.table.setHorizontalHeaderLabels(headers)
        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        self.table.verticalHeader().setVisible(False)
        self.table.setAlternatingRowColors(True)
        self.table.setShowGrid(False)

        return self.table

    def apply_styles(self):

        self.setStyleSheet(f"""
            QLabel#pageTitle {{
                font-size: 28px;
                font-weight: bold;
                color: {ACCENT};
            }}

            QLabel#subtitle {{
                color: {SECONDARY_TEXT};
            }}

            QFrame#pageFrame {{
                background-color: {CARD};
                border: 1px solid {BORDER};
                border-top: 4px solid {ACCENT};
                border-radius: 12px;
            }}

            QLineEdit, QComboBox {{
                background-color: {CARD};
                color: {TEXT};
                border: 1px solid {BORDER};
                border-radius: {BORDER_RADIUS}px;
                padding: 0px 12px;
            }}

            QLineEdit:hover, QComboBox:hover {{
                border-color: {ACCENT_BORDER};
            }}

            QLineEdit:focus, QComboBox:focus {{
                border-color: {ACCENT};
            }}

            QComboBox::drop-down {{
                border: none;
                width: 32px;
            }}

            QComboBox::down-arrow {{
                image: url("{ARROW_ICON}");
                width: 14px;
                height: 14px;
            }}

            QComboBox QAbstractItemView {{
                background-color: {CARD};
                color: {TEXT};
                border: 1px solid {BORDER};
                selection-background-color: {ACCENT_LIGHT};
                selection-color: {ACCENT};
            }}

            QPushButton {{
                border-radius: {BORDER_RADIUS}px;
                padding: 0px 18px;
                font-weight: bold;
            }}

            QPushButton#primaryButton {{
                background-color: {ACCENT};
                color: white;
                border: none;
            }}

            QPushButton#primaryButton:hover {{
                background-color: {ACCENT_HOVER};
            }}

            QPushButton#primaryButton:pressed {{
                background-color: {ACCENT_PRESSED};
            }}

            QPushButton#secondaryButton {{
                background-color: {ACCENT_LIGHT};
                color: {ACCENT};
                border: 1px solid {ACCENT_BORDER};
            }}

            QPushButton#secondaryButton:hover {{
                background-color: #FFEDD5;
            }}

            QPushButton#secondaryButton:pressed {{
                background-color: #FED7AA;
            }}

            QPushButton#returnButton {{
                background-color: {CARD};
                color: {TEXT};
                border: 1px solid {BORDER};
            }}

            QPushButton#returnButton:hover {{
                background-color: {ACCENT_LIGHT};
                border-color: {ACCENT_BORDER};
            }}

            QPushButton#returnButton:pressed {{
                background-color: #FED7AA;
            }}

            QTableWidget {{
                background-color: {CARD};
                alternate-background-color: {BACKGROUND};
                color: {TEXT};
                border: 1px solid {BORDER};
                selection-background-color: #FFEDD5;
                selection-color: {TEXT};
            }}

            QHeaderView::section {{
                background-color: {ACCENT_LIGHT};
                color: {ACCENT};
                font-weight: bold;
                padding: 10px;
                border: none;
                border-bottom: 2px solid {ACCENT_BORDER};
            }}
        """)
