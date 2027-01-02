from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QTableWidget,
    QHeaderView,
    QButtonGroup,
    QFrame,
    QSizePolicy, QMenu, QAbstractItemView, QApplication, QTableWidgetItem
)

from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QIcon, QPixmap, QPainter, QPen, QColor

from components.toast import Toast
from components.application_details import ApplicationDetails

from styles import BACKGROUND, CARD, TEXT, SECONDARY_TEXT, BORDER


class ApplicationsPage(QWidget):

    def __init__(self, controller):
        super().__init__()

        self.controller = controller

        # Applications page accent colors
        self.primary = "#0F766E"
        self.hover = "#0D9488"
        self.pressed = "#115E59"
        self.light_accent = "#F5FAF9"

        self.setup_ui()
        self.apply_styles()
        self.toast = Toast(self)
        self.load_demo_data()  # Enable only for local testing
    def setup_ui(self):

        # Main layout
        outer_layout = QHBoxLayout(self)
        outer_layout.setContentsMargins(0, 0, 0, 0)
        outer_layout.setSpacing(0)

        self.content = QWidget()
        self.content.setMaximumWidth(16777215)
        self.content.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )

        outer_layout.addStretch(1)
        outer_layout.addWidget(self.content, 1000)
        outer_layout.addStretch(1)

        self.main_layout = QVBoxLayout(self.content)
        self.main_layout.setContentsMargins(16, 8, 16, 10)
        self.main_layout.setSpacing(10)

        # ==========================
        # PAGE HEADER
        # ==========================

        self.title_layout = QHBoxLayout()
        self.title_layout.setSpacing(10)

        self.title_icon = QLabel()
        self.title_icon.setObjectName("titleIcon")
        self.title_icon.setFixedSize(36, 36)
        self.title_icon.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.title_icon.setPixmap(
            self.create_icon("folder", self.primary, 22)
        )

        self.title_text_layout = QVBoxLayout()
        self.title_text_layout.setSpacing(4)

        self.title = QLabel("Applications")
        self.title.setObjectName("pageTitle")

        self.subtitle = QLabel(
            "Manage and review incoming applications."
        )
        self.subtitle.setObjectName("subtitle")

        self.title_text_layout.addWidget(self.title)
        self.title_text_layout.addWidget(self.subtitle)

        self.title_layout.addWidget(self.title_icon)
        self.title_layout.addLayout(self.title_text_layout)
        self.title_layout.addStretch()

        self.main_layout.addLayout(self.title_layout)

        self.separator = QFrame()
        self.separator.setFrameShape(QFrame.Shape.HLine)
        self.separator.setObjectName("separator")

        self.main_layout.addWidget(self.separator)

        # ==========================
        # APPLICATION RECORDS PANEL
        # ==========================

        self.records_panel = QFrame()
        self.records_panel.setObjectName("recordsPanel")

        self.records_layout = QVBoxLayout(
            self.records_panel
        )

        self.records_layout.setContentsMargins(1, 1, 1, 1)
        self.records_layout.setSpacing(0)

        toolbar = QWidget()
        toolbar.setObjectName("recordsToolbar")

        toolbar_layout = QVBoxLayout(toolbar)
        toolbar_layout.setContentsMargins(10, 8, 10, 8)
        toolbar_layout.setSpacing(8)

        self.records_layout.addWidget(toolbar)

        # ==========================
        # SEARCH BAR
        # ==========================

        self.search_layout = QHBoxLayout()
        self.search_layout.setSpacing(6)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "Search applications..."
        )

        self.search_input.setFixedHeight(32)
        self.search_input.setMinimumWidth(90)
        self.search_input.setMaximumWidth(320)
        self.search_input.addAction(QIcon(self.create_icon("search", "#94A3B8")), QLineEdit.ActionPosition.LeadingPosition)
        self.search_input.setClearButtonEnabled(True)

        self.search_btn = QPushButton("Search")
        self.search_btn.setObjectName("searchButton")
        self.search_btn.setFixedSize(85, 32)

        self.search_btn.setIcon(
            QIcon(self.create_icon("search", "#FFFFFF"))
        )

        self.search_btn.setIconSize(QSize(16, 16))
        self.search_btn.setToolTip("Search applications")
        self.search_btn.setAccessibleName("Search applications")

        self.search_layout.addWidget(self.search_input, 1)
        self.search_layout.addWidget(self.search_btn)

        # Reset button - improved icon
        self.reset_btn = QPushButton()
        self.reset_btn.setObjectName("resetButton")
        self.reset_btn.setFixedSize(32, 32)

        self.reset_btn.setIcon(
            QIcon(self.create_icon("reset", self.primary, 24))
        )

        self.reset_btn.setIconSize(QSize(18, 18))

        self.reset_btn.setToolTip(
            "Reset search and filters"
        )

        self.reset_btn.setAccessibleName(
            "Reset search and filters"
        )

        self.reset_btn.clicked.connect(self.reset_filters)

        self.search_layout.addWidget(self.reset_btn)
        self.search_layout.addStretch(1)

        toolbar_layout.addLayout(self.search_layout)

        # ==========================
        # FILTER BUTTONS
        # ==========================

        self.filter_layout = QHBoxLayout()
        self.filter_layout.setSpacing(6)
        self.filter_group = QButtonGroup(self)
        self.filter_group.setExclusive(True)
        self.filter_buttons = []
        self.filter_specs = [
            ("All", "users", "#0F766E"),
            ("Defined", "calendar", "#15803D"),
            ("Pending", "clock", "#B45309"),
        ]
        for title, icon, color in self.filter_specs:
            button = QPushButton(f"{title}  ·  0")
            button.setObjectName("filterButton")
            button.setFixedHeight(32)
            button.setMinimumWidth(108)
            button.setCheckable(True)
            button.setIcon(QIcon(self.create_icon(icon, color, 18)))
            button.setIconSize(QSize(16, 16))
            button.setToolTip(title)
            self.filter_group.addButton(button)
            self.filter_buttons.append(button)
            self.filter_layout.addWidget(button)
        self.filter_layout.addStretch(1)
        (self.all_applications_btn, self.meeting_defined_btn,
         self.meeting_not_defined_btn) = self.filter_buttons
        self.meeting_not_defined_btn.setToolTip("Mentor Meeting Not Defined")
        self.meeting_defined_btn.setToolTip("Mentor Meeting Defined")
        self.all_applications_btn.setChecked(True)
        self.all_applications_btn.setToolTip("Show all applications")
        self.meeting_defined_btn.setToolTip("Show applications with a scheduled mentor meeting")

        self.meeting_not_defined_btn.setToolTip("Show applications without a scheduled mentor meeting")        
        toolbar_layout.insertLayout(0, self.filter_layout)

        self.columns_btn = QPushButton()
        self.columns_btn.setObjectName("resetButton")
        self.columns_btn.setFixedSize(32, 32)
        self.columns_btn.setIconSize(QSize(16, 16))
        self.columns_btn.setIcon(QIcon(self.create_icon("columns", "#475569")))
        self.columns_btn.setToolTip("Show or hide columns")
        self.columns_btn.setAccessibleName("Column visibility")
        self.columns_btn.setMenu(QMenu(self.columns_btn))
        self.compact_btn = QPushButton()
        self.compact_btn.setObjectName("resetButton")
        self.compact_btn.setFixedSize(32, 32)
        self.compact_btn.setIconSize(QSize(16, 16))
        self.compact_btn.setIcon(QIcon(self.create_icon("list", "#475569")))
        self.compact_btn.setToolTip("Toggle compact rows")
        self.compact_btn.setAccessibleName("Compact rows")
        self.compact_btn.setCheckable(True)
        self.search_layout.addWidget(self.columns_btn)
        self.search_layout.addWidget(self.compact_btn)

        # ==========================
        # APPLICATIONS TABLE
        # ==========================

        self.table = QTableWidget()

        self.table.setColumnCount(7)
        self.table.setRowCount(0)

        self.table.setHorizontalHeaderLabels([
            "ID",
            "Name",
            "Email",
            "Date",
            "Status",
            "Mentor",
            "Meeting"
        ])

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Interactive)
        for col, width in enumerate((55, 150, 210, 100, 105, 120, 110)):
            header.resizeSection(col, width)
        for col in (1, 2):
            header.setSectionResizeMode(col, QHeaderView.ResizeMode.Stretch)
        header.setMinimumSectionSize(45)
        header.setMinimumHeight(36)
        header.setDefaultAlignment(Qt.AlignmentFlag.AlignCenter)
        self.table.verticalHeader().setVisible(False)
        self.table.verticalHeader().setMinimumSectionSize(24)
        self.table.verticalHeader().setDefaultSectionSize(38)
        self.table.setAlternatingRowColors(True)
        self.table.setShowGrid(False)
        self.table.setSortingEnabled(True)
        self.table.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.table.customContextMenuRequested.connect(self.show_table_menu)
        self.table.cellDoubleClicked.connect(lambda row, col: self.show_record_details(row))
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.column_actions = []
        for index in range(self.table.columnCount()):
            action = self.columns_btn.menu().addAction(self.table.horizontalHeaderItem(index).text())
            action.setCheckable(True)
            action.setChecked(True)
            action.toggled.connect(lambda visible, col=index: self.set_column_visible(col, visible))
            self.column_actions.append(action)
        self.compact_btn.toggled.connect(self.set_compact_mode)

        # ==========================
        # EMPTY TABLE DESIGN
        # ==========================

        self.empty_state = QWidget(self.table.viewport())
        self.empty_state.setObjectName("emptyState")

        self.empty_state.setAttribute(
            Qt.WidgetAttribute.WA_TransparentForMouseEvents, False
        )

        self.empty_content = QVBoxLayout(self.empty_state)
        self.empty_content.setSpacing(5)
        self.empty_content.setContentsMargins(0, 0, 0, 0)

        self.empty_icon = QLabel()
        self.empty_icon.setObjectName("emptyIcon")
        self.empty_icon.setFixedSize(60, 60)

        self.empty_icon.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.empty_icon.setPixmap(
            self.create_icon("inbox", self.primary, 36)
        )

        self.empty_title = QLabel("No applications yet")
        self.empty_title.setObjectName("emptyTitle")

        self.empty_title.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.empty_description = QLabel(
            "Application records will appear here."
        )

        self.empty_description.setObjectName(
            "emptyDescription"
        )

        self.empty_description.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.empty_content.addStretch()

        self.empty_content.addWidget(
            self.empty_icon,
            alignment=Qt.AlignmentFlag.AlignHCenter
        )

        self.empty_content.addWidget(self.empty_title)
        self.empty_content.addWidget(self.empty_description)
        self.clear_filters_btn = QPushButton("Clear Filters")
        self.clear_filters_btn.setObjectName("clearFiltersButton")
        self.clear_filters_btn.clicked.connect(self.reset_filters)
        self.empty_content.addWidget(self.clear_filters_btn, alignment=Qt.AlignmentFlag.AlignHCenter)
        self.clear_filters_btn.hide()

        self.empty_content.addStretch()

        self.empty_layout = QVBoxLayout(
            self.table.viewport()
        )

        self.empty_layout.setContentsMargins(0, 0, 0, 0)
        self.empty_layout.addWidget(self.empty_state)

        self.table.model().rowsInserted.connect(
            self.update_empty_state
        )

        self.table.model().rowsRemoved.connect(
            self.update_empty_state
        )

        self.table.model().modelReset.connect(
            self.update_empty_state
        )

        self.table.setMinimumHeight(170)

        self.table.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Ignored
        )

        self.records_layout.addWidget(self.table, 1)

        # ==========================
        # PREFERENCES BUTTON
        # ==========================

        self.return_btn = QPushButton()
        self.return_btn.setObjectName("returnButton")
        self.return_btn.setFixedSize(36, 36)

        self.return_btn.setAccessibleName(
            "Return to Preferences Screen"
        )

        self.return_btn.setToolTip(
            "Return to Preferences Screen"
        )

        self.return_btn.setIcon(
            QIcon(self.create_icon("grid", self.primary))
        )

        self.return_btn.setIconSize(QSize(18, 18))

        self.title_layout.addWidget(
            self.return_btn,
            alignment=Qt.AlignmentFlag.AlignVCenter
        )

        self.return_btn.clicked.connect(
            self.controller.show_preferences
        )

        # ==========================
        # TABLE FOOTER
        # ==========================

        self.return_layout = QHBoxLayout()

        self.record_count = QLabel("0 applications")
        self.record_count.setObjectName("recordCount")

        footer = QWidget()
        footer.setObjectName("recordsFooter")
        footer.setLayout(self.return_layout)

        self.return_layout.setContentsMargins(16, 6, 16, 6)

        self.return_layout.addWidget(self.record_count)
        self.return_layout.addStretch()

        # Pagination
        for direction in ("previous", "next"):

            if direction == "next":

                page_number = QLabel("1")
                page_number.setObjectName("pageNumber")

                self.return_layout.addWidget(page_number)

            button = QPushButton()
            button.setObjectName("paginationButton")
            button.setFixedSize(28, 28)

            button.setIcon(
                QIcon(
                    self.create_icon(direction, "#94A3B8")
                )
            )

            button.setEnabled(False)

            button.setAccessibleName(
                direction + " page"
            )

            self.return_layout.addWidget(button)

        self.records_layout.addWidget(footer)
        self.records_body = QWidget(self.content)
        self.records_body_layout = QHBoxLayout(self.records_body)
        self.records_body_layout.setContentsMargins(0, 0, 0, 0)
        self.records_body_layout.setSpacing(8)
        self.records_body_layout.addWidget(self.records_panel, 1)
        self.details_drawer = ApplicationDetails(self.records_body)
        self.records_body_layout.addWidget(self.details_drawer)
        self.main_layout.addWidget(self.records_body, 1)

        # Pointer cursor
        for button in self.findChildren(QPushButton):

            if button.isEnabled():
                button.setCursor(
                    Qt.CursorShape.PointingHandCursor
                )

        self.search_input.textChanged.connect(self.update_empty_state)
        self.search_input.returnPressed.connect(self.update_empty_state)
        self.search_btn.clicked.connect(self.update_empty_state)
        self.filter_group.buttonClicked.connect(self.update_empty_state)
        self.table.model().dataChanged.connect(self.update_empty_state)
        self.table.model().layoutChanged.connect(self.update_empty_state)
        self.update_empty_state()

    def record_values(self, row):
        values = []
        for col in range(self.table.columnCount()):
            item = self.table.item(row, col)
            widget = self.table.cellWidget(row, col)
            label = widget.findChild(QLabel) if widget else None
            values.append(item.text() if item else label.text() if label else "")
        return values

    def show_table_menu(self, pos):
        index = self.table.indexAt(pos)
        if not index.isValid():
            return
        row = index.row()
        self.table.selectRow(row)
        values = self.record_values(row)
        menu = QMenu(self.table)
        details = menu.addAction("View Details")
        menu.addSeparator()
        actions = {}
        for label, col in (("Application ID", 0), ("Name", 1), ("Email", 2)):
            action = menu.addAction("Copy " + label)
            action.setEnabled(bool(values[col].strip()))
            actions[action] = (label, values[col])
        entire = menu.addAction("Copy Entire Row")
        actions[entire] = ("Row", "\t".join(values))
        selected = menu.exec(self.table.viewport().mapToGlobal(pos))
        if selected is details:
            self.show_record_details(row)
        elif selected in actions:
            label, value = actions[selected]
            QApplication.clipboard().setText(value)
            self.toast.notify(label + " copied", "Copied to clipboard successfully.")
        menu.deleteLater()

    def show_record_details(self, row):
        if not 0 <= row < self.table.rowCount():
            return
        keys = ("id", "name", "email", "date", "status", "mentor", "meeting")
        record = dict(zip(keys, self.record_values(row)))
        self.details_drawer.show_record(record)

    def load_demo_data(self):
        # Temporary local UI test; remove the call before pushing.
        records = [
            ("APP-001", "Alex Morgan", "alex@example.com", "28.12.2026", "Accepted", "John Smith", "Defined"),
            ("APP-002", "Sarah Wilson", "sarah@example.com", "29.12.2026", "Pending", "Not assigned", "Not Defined"),
        ]
        self.table.setSortingEnabled(False)
        self.table.setRowCount(len(records))
        for row, record in enumerate(records):
            for col, value in enumerate(record):
                self.table.setItem(row, col, QTableWidgetItem(value))
        self.table.setSortingEnabled(True)
        self.update_empty_state()

    def set_column_visible(self, column, visible):
        if not visible and sum(not self.table.isColumnHidden(i) for i in range(self.table.columnCount())) == 1 and not self.table.isColumnHidden(column):
            self.column_actions[column].setChecked(True)
            return
        self.table.setColumnHidden(column, not visible)

    def set_compact_mode(self, enabled):
        height = 28 if enabled else 38
        self.table.verticalHeader().setDefaultSectionSize(height)
        for row in range(self.table.rowCount()):
            self.table.setRowHeight(row, height)

    def reset_filters(self):
        self.search_input.clear()
        self.all_applications_btn.setChecked(True)
        self.update_empty_state()

    def create_status_badge(self, status):

        status_colors = {
            "Accepted": ("#DCFCE7", "#166534"),
            "Pending": ("#FEF3C7", "#92400E"),
            "Rejected": ("#FEE2E2", "#991B1B"),
            "In Review": ("#DBEAFE", "#1D4ED8"),
            "Defined": ("#CCFBF1", "#0F766E"),
            "Not Defined": ("#FEF3C7", "#92400E")
        }

        background, color = status_colors.get(
            status, ("#F1F5F9", "#64748B")
        )

        badge = QLabel(status)

        badge.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        badge.setFixedHeight(26)

        badge.setStyleSheet(f"""
            background-color: {background};
            color: {color};
            border: none;
            border-radius: 13px;
            padding: 2px 10px;
            font-size: 12px;
            font-weight: bold;
        """)

        container = QWidget()
        layout = QHBoxLayout(container)

        layout.setContentsMargins(4, 4, 4, 4)

        layout.addStretch()
        layout.addWidget(badge)
        layout.addStretch()

        return container
    def create_icon(self, icon_type, color, size=20):

        scale = 3
        pixmap = QPixmap(size * scale, size * scale)
        pixmap.setDevicePixelRatio(scale)
        pixmap.fill(Qt.GlobalColor.transparent)

        painter = QPainter(pixmap)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        # Scale icons to requested size
        painter.scale(size / 24, size / 24)

        pen = QPen(QColor(color))
        pen.setWidthF(1.8)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)

        painter.setPen(pen)

        # Search icon
        if icon_type == "search":

            painter.drawEllipse(3, 3, 12, 12)
            painter.drawLine(13, 13, 21, 21)

        # Return arrow
        elif icon_type == "arrow":

            painter.drawLine(20, 12, 4, 12)
            painter.drawLine(4, 12, 11, 5)
            painter.drawLine(4, 12, 11, 19)

        # Folder icon
        elif icon_type == "folder":

            painter.drawLine(3, 6, 9, 6)
            painter.drawLine(9, 6, 12, 9)
            painter.drawLine(12, 9, 21, 9)
            painter.drawLine(21, 9, 21, 20)
            painter.drawLine(21, 20, 3, 20)
            painter.drawLine(3, 20, 3, 6)

        # Empty inbox icon
        elif icon_type == "inbox":

            painter.drawLine(3, 12, 6, 4)
            painter.drawLine(6, 4, 18, 4)
            painter.drawLine(18, 4, 21, 12)

            painter.drawLine(3, 12, 3, 20)
            painter.drawLine(21, 12, 21, 20)
            painter.drawLine(3, 20, 21, 20)

            painter.drawLine(3, 12, 8, 12)
            painter.drawLine(8, 12, 10, 15)
            painter.drawLine(10, 15, 14, 15)
            painter.drawLine(14, 15, 16, 12)
            painter.drawLine(16, 12, 21, 12)

        # Users icon
        elif icon_type == "users":
            painter.drawEllipse(5, 3, 7, 7)
            painter.drawEllipse(15, 5, 5, 5)
            painter.drawArc(2, 12, 13, 10, 0, 180 * 16)
            painter.drawArc(13, 12, 9, 10, 0, 180 * 16)

        # Calendar icon
        elif icon_type == "calendar":
            painter.drawRoundedRect(3, 5, 18, 16, 2, 2)
            painter.drawLine(3, 10, 21, 10)
            painter.drawLine(8, 3, 8, 7)
            painter.drawLine(16, 3, 16, 7)
            painter.drawLine(8, 15, 11, 18)
            painter.drawLine(11, 18, 16, 13)

        # Clock icon
        elif icon_type == "clock":
            painter.drawEllipse(3, 3, 18, 18)
            painter.drawLine(12, 6, 12, 12)
            painter.drawLine(12, 12, 16, 15)

        elif icon_type == "grid":
            for x in (3, 13):
                for y in (3, 13):
                    painter.drawRoundedRect(x, y, 8, 8, 1, 1)
        elif icon_type == "reset":
            painter.drawArc(
                4, 4, 16, 16,
                0, 300 * 16
            )

            painter.drawLine(20, 12, 20, 5)
            painter.drawLine(20, 12, 13, 12)
        elif icon_type == "columns":
            painter.drawRoundedRect(3, 4, 18, 16, 2, 2)
            painter.drawLine(9, 4, 9, 20)
            painter.drawLine(15, 4, 15, 20)
        elif icon_type == "list":
            for y in (5, 10, 15, 20):
                painter.drawLine(4, y, 20, y)
        elif icon_type == "previous":
            painter.drawLine(15, 5, 8, 12)
            painter.drawLine(8, 12, 15, 19)
        elif icon_type == "next":
            painter.drawLine(9, 5, 16, 12)
            painter.drawLine(16, 12, 9, 19)

        painter.end()

        return pixmap

    # ==========================
    # EMPTY STATE UPDATE
    # ==========================

    def update_empty_state(self, *args):
        total = self.table.rowCount()
        query = self.search_input.text().strip().casefold()
        defined_only = self.meeting_defined_btn.isChecked()
        pending_only = self.meeting_not_defined_btn.isChecked()
        defined = pending = visible = 0
        for row in range(total):
            values = self.record_values(row)
            meeting = values[6].strip().casefold()
            is_defined = meeting == "defined"
            is_pending = meeting in ("not defined", "pending", "")
            defined += int(is_defined)
            pending += int(is_pending)
            matches_search = all(term in " ".join(values).casefold()
                                 for term in query.split())
            matches_filter = ((not defined_only and not pending_only)
                              or (defined_only and is_defined)
                              or (pending_only and is_pending))
            show = matches_search and matches_filter
            self.table.setRowHidden(row, not show)
            visible += int(show)
        self.all_applications_btn.setText(f"All  ·  {total}")
        self.meeting_defined_btn.setText(f"Defined  ·  {defined}")
        self.meeting_not_defined_btn.setText(f"Pending  ·  {pending}")
        self.record_count.setText(f"Showing {visible} of {total} applications")
        self.empty_state.setVisible(visible == 0)
        no_results = total > 0 and visible == 0
        self.empty_title.setText("No matching applications" if no_results else "No applications yet")
        self.empty_description.setText("Try a different search or clear your filters." if no_results else "Application records will appear here.")
        self.empty_icon.setPixmap(self.create_icon("search" if no_results else "inbox", self.primary, 36))
        self.clear_filters_btn.setVisible(no_results)
        if visible == 0 and hasattr(self, "details_drawer"):
            if not self.details_drawer.isHidden():
                self.details_drawer.close_panel()

    # ==========================
    # PAGE STYLING
    # ==========================

    def apply_styles(self):

        self.setStyleSheet(f"""

            QLabel#pageTitle {{
                font-size: 22px;
                font-weight: bold;
                color: {self.primary};
            }}

            QLabel#subtitle {{
                font-size: 14px;
                color: {SECONDARY_TEXT};
            }}

            QLabel#titleIcon {{
                background-color: #F5FAF9;
                border-radius: 12px;
            }}

            QFrame#separator {{
                background-color: {BORDER};
                border: none;
                max-height: 1px;
            }}

            QLineEdit {{
                background-color: {CARD};
                color: {TEXT};
                placeholder-text-color: {SECONDARY_TEXT};
                border: 1px solid {BORDER};
                border-radius: 8px;
                padding: 0px 12px;
            }}

            QLineEdit:hover {{
                border-color: #94A3B8;
            }}

            QLineEdit:focus {{
                border: 1px solid {self.primary};
            }}

            QPushButton#searchButton {{
                background-color: {self.primary};
                color: white;
                border: 1px solid transparent;
                border-radius: 8px;
                font-size: 12px;
                font-weight: 600;
                text-align: center;
                padding: 0px 6px;
            }}

            QPushButton#searchButton:hover {{
                background-color: {self.hover};
            }}

            QPushButton#searchButton:pressed {{
                background-color: {self.pressed};
            }}

            QFrame#recordsPanel {{
                background-color: {CARD};
                border: 1px solid {BORDER};
                border-top: 4px solid {self.primary};
                border-radius: 12px;
            }}
            QWidget#recordsToolbar, QWidget#recordsFooter {{
                background-color: transparent;
            }}
            QLabel#recordsHeading {{
                font-size: 16px;
                font-weight: bold;
                color: {TEXT};
            }}
            QPushButton#filterButton {{
                background-color: {CARD};
                color: {self.primary};
                border: 1px solid {self.primary};
                border-radius: 8px;
                padding: 0px 6px;
                font-size: 12px;
                font-weight: 600;
                text-align: center;
            }}

            QPushButton#filterButton:hover {{
                background-color: {CARD};
                border-color: {self.hover};
                color: {self.hover};
            }}

            QPushButton#filterButton:checked {{
                background-color: #F5FAF9;
                color: {self.primary};
                border: 1px solid {self.primary};
                padding: 0px 6px;
                font-weight: 700;
            }}

            QPushButton#filterButton:pressed {{
                background-color: {CARD};
                border-color: {self.pressed};
                color: {self.pressed};
            }}

            QPushButton#resetButton, QPushButton#paginationButton {{
                background-color: {CARD};
                border: 1px solid {BORDER};
                border-radius: 8px;
            }}

            QPushButton#resetButton::menu-indicator {{
                image: none;
                width: 0px;
            }}
            
            QPushButton#resetButton:checked {{
                background-color: {CARD};
                border: 1px solid {self.primary};
                color: {self.primary};
            }}
            QPushButton#resetButton:hover {{
                background-color: {CARD};
                border-color: {self.hover};
            }}
            QPushButton#resetButton:pressed {{
                background-color: {CARD};
                border-color: {self.pressed};
            }}
            QPushButton#paginationButton:disabled {{
                background-color: {CARD};
                border: 1px solid {BORDER};
                color: #94A3B8;
            }}
            QLabel#pageNumber {{ color: {SECONDARY_TEXT}; padding: 0 6px; }}
            QWidget#recordsFooter {{ border-top: 1px solid {BORDER}; }}

            QTableWidget {{
                background-color: {CARD};
                alternate-background-color: {BACKGROUND};
                color: {TEXT};
                border: none;
                selection-background-color: #E6F3F0;
                selection-color: {TEXT};
            }}

            QHeaderView {{
                background-color: #F5FAF9;
            }}

            QHeaderView::section {{
                background-color: #F5FAF9;
                color: {self.primary};
                font-size: 13px;
                font-weight: 600;
                padding: 6px;
                border: none;
                border-bottom: 1px solid {BORDER};
            }}

            QWidget#emptyState {{
                background-color: transparent;
            }}

            QLabel#emptyIcon {{
                background-color: {self.light_accent};
                border-radius: 30px;
            }}

            QPushButton#clearFiltersButton {{
                background-color: {CARD};
                color: {self.primary};
                border: 1px solid {self.primary};
                border-radius: 8px;
                padding: 6px 12px;
                font-weight: 600;
            }}
            QPushButton#clearFiltersButton:hover {{
                background-color: {CARD};
                border-color: {self.hover};
            }}
            QPushButton#clearFiltersButton:pressed {{
                background-color: {CARD};
                border-color: {self.pressed};
            }}
            QLabel#emptyTitle {{
                color: #334155;
                font-size: 17px;
                font-weight: bold;
                background-color: transparent;
            }}

            QLabel#emptyDescription {{
                color: {SECONDARY_TEXT};
                font-size: 13px;
                background-color: transparent;
            }}

            QLabel#recordCount {{
                color: {SECONDARY_TEXT};
                font-size: 13px;
            }}

            QPushButton#returnButton {{
                background-color: {CARD};
                color: {TEXT};
                border: 1px solid {BORDER};
                border-radius: 8px;
                padding: 0px;
            }}

            QPushButton#returnButton:hover {{
                background-color: {CARD};
                border-color: {self.hover};
            }}

            QPushButton#returnButton:pressed {{
                background-color: {CARD};
                border-color: {self.pressed};
            }}
            QMenu {{
    background-color: #FFFFFF;
    color: #334155;
    border: 1px solid #E2E8F0;
    border-radius: 8px;
    padding: 6px;
}}

QMenu::item {{
    background-color: transparent;
    color: #334155;
    padding: 8px 24px;
    border-radius: 5px;
}}

QMenu::item:selected {{
    background-color: #F0FDFA;
    color: #0F766E;
}}

QMenu::indicator {{
    width: 16px;
    height: 16px;
}}

        """)
