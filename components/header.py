from PyQt6.QtWidgets import (QFrame, QHBoxLayout, QLabel, QPushButton,
                             QMenu, QWidget, QVBoxLayout, QWidgetAction)
from PyQt6.QtGui import QPixmap, QPainter, QPen, QColor, QIcon
from PyQt6.QtCore import Qt, QPoint


class Header(QFrame):
    def __init__(self):
        super().__init__()
        self.setObjectName('topHeader')
        self.setFixedHeight(44)
        self.is_admin = False
        self.page_styles = {
            'Preferences': ('settings', '#4F46E5'),
            'Preferences Admin': ('settings', '#7C3AED'),
            'Admin Preferences': ('settings', '#7C3AED'),
            'Applications': ('folder', '#0F766E'),
            'Mentor Interview': ('users', '#2563EB'),
            'Interviews': ('calendar', '#B45309'),
            'Admin': ('shield', '#7C3AED'),
        }
        self.setup_ui()
        self.apply_styles()
        self.set_title('Preferences')
        self.set_role(False)

    def setup_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(18, 0, 18, 0)
        layout.setSpacing(9)
        self.home_icon = QLabel()
        self.home_icon.setFixedSize(18, 18)
        self.home_icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.home_icon.setPixmap(self.create_icon('home', '#64748B', 16))
        self.workspace_label = QLabel('Workspace')
        self.workspace_label.setObjectName('workspaceLabel')
        self.chevron = QLabel()
        self.chevron.setFixedSize(14, 18)
        self.chevron.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.chevron.setPixmap(self.create_icon('chevron', '#94A3B8', 14))
        self.page_icon = QLabel()
        self.page_icon.setFixedSize(18, 18)
        self.page_icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title = QLabel('Preferences')
        self.title.setObjectName('pageTitle')
        for widget in (self.home_icon, self.workspace_label, self.chevron,
                       self.page_icon, self.title):
            layout.addWidget(widget)
        layout.addStretch()
        self.role_badge = QPushButton('U')
        self.role_badge.setObjectName('roleBadge')
        self.role_badge.setFixedSize(30, 30)
        self.role_badge.setCursor(Qt.CursorShape.PointingHandCursor)
        self.role_badge.clicked.connect(self.open_profile_menu)
        layout.addWidget(self.role_badge)

    def set_title(self, title):
        icon, color = self.page_styles.get(title, ('folder', '#64748B'))
        self.title.setText('Admin Preferences' if title == 'Preferences Admin' else title)
        self.title.setStyleSheet(f'color: {color}; font-size: 13px; font-weight: 600; background: transparent; border: none;')
        self.page_icon.setPixmap(self.create_icon(icon, color, 17))

    def set_role(self, is_admin):
        self.is_admin = bool(is_admin)
        self.role_badge.setText('A' if self.is_admin else 'U')
        self.role_badge.setToolTip('Open administrator profile' if self.is_admin else 'Open user profile')
        self.role_badge.setAccessibleName('Administrator profile menu' if self.is_admin else 'User profile menu')
        self.role_badge.setProperty('role', 'admin' if self.is_admin else 'user')
        self.role_badge.style().unpolish(self.role_badge)
        self.role_badge.style().polish(self.role_badge)
        self.role_badge.update()

    def open_profile_menu(self):
        menu = QMenu(self)
        menu.setMinimumWidth(210)
        menu.setStyleSheet("""
            QMenu { background: #FFFFFF; color: #334155; border: 1px solid #E2E8F0; border-radius: 10px; padding: 5px; }
            QMenu::item { padding: 7px 12px; border-radius: 6px; }
            QMenu::item:selected { background: #F5F3FF; color: #4F46E5; }
            QMenu::item:disabled { color: #94A3B8; }
            QMenu::separator { height: 1px; background: #E2E8F0; margin: 4px 6px; }
        """)
        profile = QWidget(menu)
        profile.setStyleSheet('background: #FFFFFF; border: none;')
        layout = QHBoxLayout(profile)
        layout.setContentsMargins(8, 8, 8, 5)
        layout.setSpacing(9)
        role = 'Administrator' if self.is_admin else 'User'
        bg, fg = ('#581C87', '#E9D5FF') if self.is_admin else ('#312E81', '#C7D2FE')
        avatar = QLabel('A' if self.is_admin else 'U')
        avatar.setFixedSize(36, 36)
        avatar.setAlignment(Qt.AlignmentFlag.AlignCenter)
        avatar.setStyleSheet(f'background: {bg}; color: {fg}; border-radius: 18px; font-size: 16px; font-weight: 700;')
        name = QLabel(role)
        name.setStyleSheet('color: #0F172A; font-size: 13px; font-weight: 700;')
        account = QLabel('Admin account' if self.is_admin else 'Standard account')
        account.setStyleSheet('color: #64748B; font-size: 12px;')
        session = QLabel('● Active session')
        session.setStyleSheet('color: #15803D; font-size: 12px;')
        layout.addWidget(avatar, alignment=Qt.AlignmentFlag.AlignVCenter)
        info = QVBoxLayout()
        info.setSpacing(2)
        for widget in (name, account, session):
            info.addWidget(widget)
        layout.addLayout(info)
        layout.addStretch()
        profile_action = QWidgetAction(menu)
        profile_action.setDefaultWidget(profile)
        menu.addAction(profile_action)
        menu.addSeparator()
        window = self.window()
        callbacks = {}

        def add_action(label, icon, color, callback):
            action = menu.addAction(QIcon(self.create_icon(icon, color, 18)), label)
            action.setEnabled(callable(callback))
            if callable(callback):
                callbacks[action] = callback

        add_action('Preferences', 'settings', '#64748B', getattr(window, 'show_preferences', None))
        if self.is_admin:
            show_page = getattr(window, 'show_page', None)
            add_action('Admin Panel', 'shield', '#7C3AED',
                       (lambda: show_page('admin')) if callable(show_page) else None)
        menu.addSeparator()
        add_action('Logout', 'logout', '#DC2626', getattr(window, 'logout', None))
        menu.ensurePolished()
        anchor = self.role_badge.mapToGlobal(QPoint(self.role_badge.width(), self.role_badge.height()))
        selected = menu.exec(QPoint(anchor.x() - menu.sizeHint().width(), anchor.y() + 6))
        callback = callbacks.get(selected)
        menu.deleteLater()
        if callback is not None:
            callback()

    def create_icon(self, icon_type, color, size=16):
        scale = 3
        pixmap = QPixmap(size * scale, size * scale)
        pixmap.setDevicePixelRatio(scale)
        pixmap.fill(Qt.GlobalColor.transparent)
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.scale(size / 24, size / 24)
        pen = QPen(QColor(color))
        pen.setWidthF(1.8)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
        painter.setPen(pen)
        if icon_type == 'home':
            lines = [(3,11,12,3),(12,3,21,11),(5,10,5,21),(19,10,19,21),(5,21,19,21)]
            painter.drawRect(10,14,4,7)
        elif icon_type == 'chevron':
            lines = [(9,6,15,12),(15,12,9,18)]
        elif icon_type == 'folder':
            lines = [(3,6,9,6),(9,6,12,9),(12,9,21,9),(21,9,21,20),(21,20,3,20),(3,20,3,6)]
        elif icon_type == 'users':
            lines = []
            painter.drawEllipse(5,3,7,7)
            painter.drawEllipse(15,5,5,5)
            painter.drawArc(2,12,13,10,0,180*16)
            painter.drawArc(13,12,9,10,0,180*16)
        elif icon_type == 'calendar':
            painter.drawRoundedRect(3,5,18,16,2,2)
            lines = [(3,10,21,10),(8,3,8,7),(16,3,16,7)]
        elif icon_type == 'shield':
            lines = [(12,3,21,7),(21,7,19,16),(19,16,12,22),(12,22,5,16),(5,16,3,7),(3,7,12,3)]
        elif icon_type == 'settings':
            painter.drawEllipse(4,4,16,16)
            painter.drawEllipse(9,9,6,6)
            lines = [(12,1,12,4),(12,20,12,23),(1,12,4,12),(20,12,23,12)]
        elif icon_type == 'user':
            painter.drawEllipse(8,3,8,8)
            painter.drawArc(4,13,16,12,0,180*16)
            lines = []
        elif icon_type == 'logout':
            lines = [(10,4,4,4),(4,4,4,20),(4,20,10,20),(9,12,21,12),(16,7,21,12),(21,12,16,17)]
        else:
            lines = []
        for line in lines:
            painter.drawLine(*line)
        painter.end()
        return pixmap

    def apply_styles(self):
        self.setStyleSheet('''
            QFrame#topHeader { background-color: #FFFFFF; border: none; border-bottom: 1px solid #E2E8F0; }
            QLabel { background-color: transparent; border: none; }
            QLabel#workspaceLabel { color: #64748B; font-size: 12px; font-weight: 500; }
            QPushButton#roleBadge { border-radius: 15px; padding: 0px; font-size: 13px; font-weight: 700; border: none; }
            QPushButton#roleBadge[role="user"] { color: #C7D2FE; background-color: #312E81; }
            QPushButton#roleBadge[role="admin"] { color: #E9D5FF; background-color: #581C87; }
            QPushButton#roleBadge[role="user"]:hover { background-color: #4338CA; }
            QPushButton#roleBadge[role="admin"]:hover { background-color: #7E22CE; }
            QPushButton#roleBadge:focus { border: 1px solid #818CF8; }
        ''')
