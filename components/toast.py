from PyQt6.QtCore import Qt, QTimer, QPoint, QPropertyAnimation, QEasingCurve, QEvent, QElapsedTimer
from PyQt6.QtWidgets import QFrame, QLabel, QPushButton, QHBoxLayout, QVBoxLayout, QProgressBar


class Toast(QFrame):
    COLORS = {'success': ('#15803D', '✓'), 'error': ('#DC2626', '×'),
              'warning': ('#B45309', '!'), 'info': ('#2563EB', 'i')}

    def __init__(self, parent):
        super().__init__(parent)
        self.setObjectName('toastCard')
        self.setFixedWidth(290)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 10, 12, 10)
        layout.setSpacing(8)
        row = QHBoxLayout()
        self.symbol = QLabel()
        self.symbol.setFixedSize(28, 28)
        self.symbol.setAlignment(Qt.AlignmentFlag.AlignCenter)
        row.addWidget(self.symbol)
        text = QVBoxLayout()
        text.setSpacing(3)
        self.title = QLabel()
        self.title.setWordWrap(True)
        self.title.setStyleSheet('color: #0F172A; font-weight: 700; font-size: 13px;')
        self.message = QLabel()
        self.message.setWordWrap(True)
        self.message.setStyleSheet('color: #64748B; font-size: 12px;')
        text.addWidget(self.title)
        text.addWidget(self.message)
        row.addLayout(text, 1)
        close = QPushButton('×')
        close.setFixedSize(22, 22)
        close.setAccessibleName('Dismiss notification')
        close.setCursor(Qt.CursorShape.PointingHandCursor)
        close.setStyleSheet('QPushButton { background: transparent; border: none; color: #64748B; font-size: 18px; } QPushButton:hover { background: #F1F5F9; border-radius: 5px; }')
        close.clicked.connect(self.dismiss)
        row.addWidget(close, alignment=Qt.AlignmentFlag.AlignTop)
        layout.addLayout(row)
        self.progress = QProgressBar()
        self.progress.setTextVisible(False)
        self.progress.setFixedHeight(3)
        self.progress.setRange(0, 1000)
        layout.addWidget(self.progress)
        self.timer = QTimer(self)
        self.timer.setInterval(30)
        self.timer.timeout.connect(self.tick)
        self.clock = QElapsedTimer()
        self.animation = QPropertyAnimation(self, b'pos', self)
        self.animation.setDuration(220)
        self.animation.setEasingCurve(QEasingCurve.Type.OutCubic)
        parent.installEventFilter(self)
        self.hide()

    def notify(self, title, message, kind='success', duration=3000):
        self.timer.stop()
        self.animation.stop()
        color, symbol = self.COLORS.get(kind, self.COLORS['info'])
        self.setStyleSheet('QFrame#toastCard { background: white; border: 1px solid #E2E8F0; border-radius: 10px; } QLabel { background: transparent; border: none; }')
        self.symbol.setText(symbol)
        self.symbol.setStyleSheet(f'color: {color}; background: #F1F5F9; border-radius: 14px; font-size: 18px; font-weight: bold;')
        self.progress.setStyleSheet(f'QProgressBar {{ background: #E2E8F0; border: none; border-radius: 1px; }} QProgressBar::chunk {{ background: {color}; border-radius: 1px; }}')
        self.title.setText(title)
        self.message.setText(message)
        self.duration = max(1, int(duration))
        self.progress.setValue(1000)
        self.adjustSize()
        target = self.target_position()
        self.move(target + QPoint(0, 18))
        self.show()
        self.raise_()
        self.animation.setStartValue(self.pos())
        self.animation.setEndValue(target)
        self.animation.start()
        self.clock.start()
        self.timer.start()

    def target_position(self):
        parent = self.parentWidget()
        return QPoint(max(0, parent.width() - self.width() - 18), max(0, parent.height() - self.height() - 18))

    def tick(self):
        remaining = max(0, self.duration - self.clock.elapsed())
        self.progress.setValue(int(1000 * remaining / self.duration))
        if not remaining:
            self.dismiss()

    def dismiss(self):
        self.timer.stop()
        self.animation.stop()
        self.hide()

    def eventFilter(self, obj, event):
        if obj is self.parentWidget():
            if event.type() == QEvent.Type.Resize and self.isVisible():
                self.animation.stop()
                self.move(self.target_position())
            elif event.type() == QEvent.Type.Hide:
                self.dismiss()
        return super().eventFilter(obj, event)
