from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor, QPainter, QPen
from PyQt6.QtWidgets import (
    QButtonGroup,
    QCheckBox,
    QComboBox,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from styles import ACCENT, BACKGROUND, BORDER, CARD, PRIMARY, SECONDARY_TEXT, TEXT


class ModernComboBox(QComboBox):
    """Combo box with a small custom chevron."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("adminModernComboBox")

    def paintEvent(self, event):
        super().paintEvent(event)

        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        pen = QPen(QColor(SECONDARY_TEXT))
        pen.setWidthF(1.7)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
        painter.setPen(pen)

        center_x = self.width() - 19
        center_y = self.height() // 2
        painter.drawLine(center_x - 4, center_y - 2, center_x, center_y + 2)
        painter.drawLine(center_x, center_y + 2, center_x + 4, center_y - 2)
        painter.end()


class AdminPreferencesPage(QWidget):
    """Workspace preferences for administrator users."""

    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.setup_ui()

    def setup_ui(self):
        self.setObjectName("adminPreferencesPage")
        self.setStyleSheet(f"""
            QWidget#adminPreferencesPage {{ background-color: {BACKGROUND}; }}
            QLabel {{ color: {TEXT}; background-color: transparent; }}
            QLabel#pageTitle {{ font-size: 26px; font-weight: 700; }}
            QLabel#pageSubtitle {{ color: {SECONDARY_TEXT}; font-size: 14px; }}
            QLabel#sectionTitle {{ font-size: 17px; font-weight: 600; }}
            QLabel#helpText {{ color: {SECONDARY_TEXT}; font-size: 13px; }}
            QLabel#fieldLabel {{ color: {SECONDARY_TEXT}; font-size: 12px; font-weight: 600; }}
            QLabel#roleCue {{ color: #6D28D9; background-color: #F3E8FF; border: 1px solid #DDD6FE; border-radius: 10px; padding: 3px 9px; font-size: 10px; font-weight: 700; }}
            QLabel#saveStatus {{ color: {SECONDARY_TEXT}; font-size: 12px; }}
            QFrame#settingsCard {{ background-color: {CARD}; border: 1px solid {BORDER}; border-radius: 12px; }}
            QLineEdit, QComboBox {{ background-color: {CARD}; color: {TEXT}; border: 1px solid {BORDER}; border-radius: 8px; padding: 9px 11px; }}
            QLineEdit:hover, QComboBox:hover {{ border-color: {ACCENT}; }}
            QLineEdit:focus, QComboBox:focus {{ border-color: {PRIMARY}; }}
            QComboBox::drop-down {{ subcontrol-origin: padding; subcontrol-position: top right; width: 32px; border: none; }}
            QComboBox#adminModernComboBox::down-arrow {{ image: none; width: 0px; height: 0px; }}
            QCheckBox {{ spacing: 10px; }}
            QPushButton#moduleButton {{ background-color: {CARD}; color: {SECONDARY_TEXT}; border: 1px solid {BORDER}; border-radius: 8px; min-height: 42px; padding: 0 16px; font-weight: 600; }}
            QPushButton#moduleButton:hover {{ background-color: #F5F3FF; border-color: #A78BFA; color: #6D28D9; }}
            QPushButton#moduleButton:pressed {{ background-color: #EDE9FE; }}
            QPushButton#moduleButton:checked {{ background-color: #6D28D9; color: white; border-color: #6D28D9; }}
            QPushButton#adminButton {{ background-color: #6D28D9; color: white; border: 1px solid #6D28D9; border-radius: 8px; min-height: 42px; padding: 0 16px; font-weight: 600; }}
            QPushButton#adminButton:hover {{ background-color: #7C3AED; border-color: #7C3AED; }}
            QPushButton#adminButton:pressed {{ background-color: #5B21B6; border-color: #5B21B6; }}
            QPushButton#closeButton {{ background-color: transparent; color: {SECONDARY_TEXT}; border: 1px solid {BORDER}; border-radius: 8px; min-height: 42px; padding: 0 16px; font-weight: 600; }}
            QPushButton#closeButton:hover {{ background-color: {CARD}; border-color: {ACCENT}; color: {PRIMARY}; }}
            QPushButton#closeButton:pressed {{ background-color: #EEF2FF; }}
            QPushButton#saveButton {{ background-color: {PRIMARY}; color: white; border: 1px solid {PRIMARY}; border-radius: 8px; min-height: 42px; padding: 0 18px; font-weight: 600; }}
            QPushButton#saveButton:hover {{ background-color: {ACCENT}; border-color: {ACCENT}; }}
            QPushButton#saveButton:pressed {{ background-color: #3730A3; border-color: #3730A3; }}
        """)

        root = QVBoxLayout(self)
        root.setContentsMargins(30, 24, 30, 24)
        root.setSpacing(18)

        heading = QHBoxLayout()
        heading_text = QVBoxLayout()
        heading_text.setSpacing(5)

        title = QLabel("Admin Preferences")
        title.setObjectName("pageTitle")
        subtitle = QLabel("Configure workspace defaults and administrator notifications.")
        subtitle.setObjectName("pageSubtitle")
        heading_text.addWidget(title)
        heading_text.addWidget(subtitle)

        heading.addLayout(heading_text)
        heading.addStretch()

        self.role_cue = QLabel("ADMIN")
        self.role_cue.setObjectName("roleCue")
        self.admin_button = QPushButton("Admin")
        self.admin_button.setObjectName("adminButton")
        self.admin_button.clicked.connect(
            lambda: self.controller.show_page("admin")
        )
        self.close_button = QPushButton("Close")
        self.close_button.setObjectName("closeButton")
        self.close_button.setToolTip("Return to Applications")
        self.close_button.clicked.connect(
            lambda: self.controller.show_page("applications")
        )

        heading.addWidget(self.role_cue)
        heading.addWidget(self.admin_button)
        heading.addWidget(self.close_button)
        root.addLayout(heading)

        module_row = QHBoxLayout()
        module_row.setSpacing(10)
        self.module_group = QButtonGroup(self)
        self.module_group.setExclusive(True)
        self.module_buttons = []

        for index, name in enumerate(
            ["Workspace", "Notifications", "Member defaults"]
        ):
            button = QPushButton(name)
            button.setObjectName("moduleButton")
            button.setCheckable(True)
            button.clicked.connect(
                lambda checked=False, page=index: self.module_stack.setCurrentIndex(page)
            )
            self.module_group.addButton(button, index)
            self.module_buttons.append(button)
            module_row.addWidget(button)

        module_row.addStretch()
        root.addLayout(module_row)

        self.module_stack = QStackedWidget()
        self.module_stack.addWidget(self._build_workspace_module())
        self.module_stack.addWidget(self._build_notifications_module())
        self.module_stack.addWidget(self._build_member_defaults_module())
        root.addWidget(self.module_stack, 1)
        self.module_buttons[0].setChecked(True)

        footer = QHBoxLayout()
        footer.addStretch()
        self.save_status = QLabel("")
        self.save_status.setObjectName("saveStatus")
        self.save_button = QPushButton("Save changes")
        self.save_button.setObjectName("saveButton")
        self.save_button.clicked.connect(self._show_saved_status)
        footer.addWidget(self.save_status)
        footer.addWidget(self.save_button)
        root.addLayout(footer)

    def _build_workspace_module(self):
        card, layout = self._make_card(
            "Workspace details",
            "Set the workspace name and regional defaults used across the CRM.",
        )

        fields = QGridLayout()
        fields.setHorizontalSpacing(16)
        fields.setVerticalSpacing(9)

        self.workspace_name_input = QLineEdit("Nexus CRM")
        self.workspace_name_input.setPlaceholderText("Workspace name")
        self.default_language_combo = ModernComboBox()
        self.default_language_combo.addItems(
            ["English", "Türkçe", "Nederlands"]
        )
        self.date_format_combo = ModernComboBox()
        self.date_format_combo.addItems(
            ["DD/MM/YYYY", "MM/DD/YYYY", "YYYY-MM-DD"]
        )

        fields.addWidget(self._field_label("WORKSPACE NAME"), 0, 0)
        fields.addWidget(self._field_label("DEFAULT LANGUAGE"), 0, 1)
        fields.addWidget(self.workspace_name_input, 1, 0)
        fields.addWidget(self.default_language_combo, 1, 1)
        fields.addWidget(self._field_label("DATE FORMAT"), 2, 0)
        fields.addWidget(self.date_format_combo, 3, 0)
        fields.setColumnStretch(0, 1)
        fields.setColumnStretch(1, 1)

        layout.addLayout(fields)
        layout.addStretch()
        return card

    def _build_notifications_module(self):
        card, layout = self._make_card(
            "Administrative notifications",
            "Choose which workspace events should appear in your notifications.",
        )

        self.new_application_alerts = QCheckBox("New application received")
        self.new_application_alerts.setChecked(True)
        self.interview_change_alerts = QCheckBox("Interview schedule changed")
        self.interview_change_alerts.setChecked(True)
        self.weekly_workspace_summary = QCheckBox("Weekly workspace summary")

        layout.addWidget(self.new_application_alerts)
        layout.addWidget(self.interview_change_alerts)
        layout.addWidget(self.weekly_workspace_summary)
        layout.addStretch()
        return card

    def _build_member_defaults_module(self):
        card, layout = self._make_card(
            "Member defaults",
            "Choose the default preferences for new workspace members.",
        )

        fields = QGridLayout()
        fields.setHorizontalSpacing(16)
        fields.setVerticalSpacing(9)

        self.member_language_combo = ModernComboBox()
        self.member_language_combo.addItems(
            ["English", "Türkçe", "Nederlands"]
        )
        self.member_date_format_combo = ModernComboBox()
        self.member_date_format_combo.addItems(
            ["DD/MM/YYYY", "MM/DD/YYYY", "YYYY-MM-DD"]
        )
        self.member_application_updates = QCheckBox(
            "Enable application update notifications by default"
        )
        self.member_application_updates.setChecked(True)

        fields.addWidget(self._field_label("DEFAULT LANGUAGE"), 0, 0)
        fields.addWidget(self._field_label("DATE FORMAT"), 0, 1)
        fields.addWidget(self.member_language_combo, 1, 0)
        fields.addWidget(self.member_date_format_combo, 1, 1)

        layout.addLayout(fields)
        layout.addWidget(self.member_application_updates)
        layout.addStretch()
        return card

    @staticmethod
    def _make_card(title, description):
        card = QFrame()
        card.setObjectName("settingsCard")

        layout = QVBoxLayout(card)
        layout.setContentsMargins(22, 20, 22, 22)
        layout.setSpacing(14)

        section_title = QLabel(title)
        section_title.setObjectName("sectionTitle")
        help_text = QLabel(description)
        help_text.setObjectName("helpText")
        help_text.setWordWrap(True)

        layout.addWidget(section_title)
        layout.addWidget(help_text)
        return card, layout

    @staticmethod
    def _field_label(text):
        label = QLabel(text)
        label.setObjectName("fieldLabel")
        return label

    def _show_saved_status(self):
        # Persistence is outside the current frontend-only project scope.
        self.save_status.setText("Settings saved for this session.")