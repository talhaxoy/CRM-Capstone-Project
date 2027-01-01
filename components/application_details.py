from PyQt6.QtCore import Qt, QPropertyAnimation, QEasingCurve
from PyQt6.QtWidgets import QFrame, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QScrollArea
from PyQt6.QtGui import QShortcut, QKeySequence


class ApplicationDetails(QFrame):
    def __init__(self, parent):
        super().__init__(parent)
        self.setObjectName('applicationDrawer')
        self.setMaximumWidth(0)
        self.setMinimumWidth(0)
        self.setStyleSheet('''
            QFrame#applicationDrawer { background: white; border: 1px solid #E2E8F0; border-radius: 12px; }
            QLabel { color: #0F172A; background: transparent; border: none; }
            QLabel[muted="true"] { color: #64748B; font-size: 12px; }
            QPushButton { background: #F0FDFA; color: #0F766E; border: 1px solid #CCFBF1; border-radius: 8px; padding: 8px; }
            QPushButton:hover { background: #CCFBF1; }
            QScrollArea { border: none; background: white; }
        ''')
        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 14, 14, 14)
        top = QHBoxLayout()
        title = QLabel('Application Details')
        title.setStyleSheet('font-size: 16px; font-weight: bold;')
        top.addWidget(title)
        top.addStretch()
        close = QPushButton('×')
        close.setFixedSize(32, 32)
        close.setToolTip('Close details (Esc)')
        close.clicked.connect(self.close_panel)
        top.addWidget(close)
        layout.addLayout(top)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        body = QWidget()
        body.setStyleSheet('background: white;')
        content = QVBoxLayout(body)
        content.setContentsMargins(0, 8, 0, 8)
        content.setSpacing(12)
        self.avatar = QLabel('—')
        self.avatar.setFixedSize(52, 52)
        self.avatar.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.avatar.setStyleSheet('background: #CCFBF1; color: #0F766E; border-radius: 26px; font-size: 20px; font-weight: bold;')
        content.addWidget(self.avatar)
        self.name = QLabel()
        self.name.setWordWrap(True)
        self.name.setStyleSheet('font-size: 20px; font-weight: bold;')
        content.addWidget(self.name)
        self.status = QLabel()
        self.status.setAlignment(Qt.AlignmentFlag.AlignCenter)
        content.addWidget(self.status, alignment=Qt.AlignmentFlag.AlignLeft)
        self.fields = {}
        for section, fields in [('Application Information', [('id', 'Application ID'), ('email', 'Email'), ('date', 'Application date')]), ('Mentor Meeting', [('mentor', 'Assigned mentor'), ('meeting', 'Meeting status')])]:
            heading = QLabel(section)
            heading.setStyleSheet('font-size: 14px; font-weight: bold; color: #0F766E; padding-top: 10px;')
            content.addWidget(heading)
            for key, label in fields:
                caption = QLabel(label)
                caption.setProperty('muted', True)
                content.addWidget(caption)
                value = QLabel('—')
                value.setTextFormat(Qt.TextFormat.PlainText)
                value.setWordWrap(True)
                value.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
                content.addWidget(value)
                self.fields[key] = value
        content.addStretch()
        scroll.setWidget(body)
        layout.addWidget(scroll, 1)
        self.name.setTextFormat(Qt.TextFormat.PlainText)
        self.status.setTextFormat(Qt.TextFormat.PlainText)
        self.animation = QPropertyAnimation(self, b'maximumWidth', self)
        self.animation.setDuration(250)
        self.animation.setEasingCurve(QEasingCurve.Type.InOutCubic)
        self.animation.finished.connect(self._finished)
        self.closing = False
        self.escape = QShortcut(QKeySequence('Esc'), parent)
        self.escape.setContext(Qt.ShortcutContext.WidgetWithChildrenShortcut)
        self.escape.activated.connect(self.close_panel)
        self.escape.setEnabled(False)
        self.hide()

    def show_record(self, record):
        name = record.get('name') or 'Unknown applicant'
        self.name.setText(name)
        self.avatar.setText(''.join(word[0].upper() for word in name.split()[:2]))
        status = record.get('status') or 'Unknown'
        self.status.setText(status)
        bg, fg = {'Accepted': ('#DCFCE7', '#166534'), 'Pending': ('#FEF3C7', '#92400E'), 'Rejected': ('#FEE2E2', '#991B1B'), 'In Review': ('#DBEAFE', '#1D4ED8')}.get(status, ('#F1F5F9', '#475569'))
        self.status.setStyleSheet(f'background: {bg}; color: {fg}; border-radius: 10px; padding: 5px 12px; font-weight: bold;')
        for key, label in self.fields.items():
            label.setText(record.get(key) or '—')
        self.animation.stop()
        self.closing = False
        start = self.width() if self.isVisible() else 0
        self.setMaximumWidth(start)
        self.show()
        self.escape.setEnabled(True)
        self.animation.setStartValue(start)
        self.animation.setEndValue(min(400, max(260, int(self.parentWidget().width() * .42))))
        self.animation.start()

    def close_panel(self):
        if self.isHidden():
            return
        self.animation.stop()
        self.closing = True
        self.escape.setEnabled(False)
        self.animation.setStartValue(self.width())
        self.animation.setEndValue(0)
        self.animation.start()

    def _finished(self):
        if self.closing:
            self.hide()
