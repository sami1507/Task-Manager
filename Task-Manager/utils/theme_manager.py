"""
Theme Manager - Beautiful gradient themes with glass morphism
"""

from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QColor, QPalette
from enum import Enum

class Theme(Enum):
    """Available themes"""
    LIGHT = "light"
    DARK = "dark"
    OCEAN = "ocean"
    SUNSET = "sunset"
    FOREST = "forest"

class ThemeManager:
    """Manages application themes with beautiful gradients"""
    
    def __init__(self):
        self.current_theme = Theme.DARK
        self.themes = {
            Theme.LIGHT: self._light_theme(),
            Theme.DARK: self._dark_theme(),
            Theme.OCEAN: self._ocean_theme(),
            Theme.SUNSET: self._sunset_theme(),
            Theme.FOREST: self._forest_theme(),
        }
    
    def _light_theme(self) -> str:
        """Light theme stylesheet"""
        return """
        QWidget {
            background-color: transparent;
            color: #2c3e50;
            font-family: 'Segoe UI', Arial;
        }
        QMainWindow, QDialog {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                stop:0 #f5f7fa, stop:1 #c3cfe2);
        }
        QPushButton {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #4959bb, stop:1 #764ba2);
            color: white;
            border: none;
            border-radius: 12px;
            padding: 12px 24px;
            font-weight: bold;
            font-size: 11pt;
        }
        QPushButton:hover {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #764ba2, stop:1 #4959bb);
        }
        QPushButton:pressed {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #5a4d8a, stop:1 #5566c2);
        }
        QLineEdit, QTextEdit, QComboBox {
            background-color: rgba(255, 255, 255, 0.9);
            border: 2px solid rgba(102, 126, 234, 0.3);
            border-radius: 10px;
            padding: 10px;
            font-size: 10pt;
        }
        QLineEdit:focus, QTextEdit:focus, QComboBox:focus {
            border: 2px solid #4959bb;
        }
        QListWidget, QTableWidget {
            background-color: rgba(255, 255, 255, 0.8);
            border: none;
            border-radius: 15px;
            padding: 10px;
        }
        QListWidget::item {
            background-color: rgba(255, 255, 255, 0.95);
            border-radius: 10px;
            padding: 15px;
            margin: 5px;
            border-left: 4px solid #4959bb;
        }
        QListWidget::item:hover {
            background-color: rgba(102, 126, 234, 0.1);
        }
        QListWidget::item:selected {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 rgba(102, 126, 234, 0.2), stop:1 rgba(118, 75, 162, 0.2));
        }
        QLabel {
            color: #2c3e50;
        }
        QProgressBar {
            border: none;
            border-radius: 10px;
            background-color: rgba(200, 200, 200, 0.3);
            text-align: center;
            height: 20px;
        }
        QProgressBar::chunk {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #4959bb, stop:1 #764ba2);
            border-radius: 10px;
        }
        """
    
    def _dark_theme(self) -> str:
        """Dark theme stylesheet"""
        return """
        QWidget {
            background-color: transparent;
            color: #ffffff;
            font-family: 'Segoe UI', Arial;
        }
        QMainWindow, QDialog {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                stop:0 #0f0c29, stop:0.5 #302b63, stop:1 #24243e);
        }
        QPushButton {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #f093fb, stop:1 #f5576c);
            color: white;
            border: none;
            border-radius: 12px;
            padding: 12px 24px;
            font-weight: bold;
            font-size: 11pt;
        }
        QPushButton:hover {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #f5576c, stop:1 #f093fb);
        }
        QPushButton:pressed {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #d14560, stop:1 #d881e8);
        }
        QPushButton#secondary {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #4facfe, stop:1 #00f2fe);
        }
        QPushButton#secondary:hover {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #00f2fe, stop:1 #4facfe);
        }
        QLineEdit, QTextEdit, QComboBox, QDateTimeEdit {
            background-color: rgba(255, 255, 255, 0.1);
            border: 2px solid rgba(255, 255, 255, 0.2);
            border-radius: 10px;
            padding: 10px;
            color: white;
            font-size: 10pt;
        }
        QLineEdit:focus, QTextEdit:focus, QComboBox:focus, QDateTimeEdit:focus {
            border: 2px solid #f093fb;
            background-color: rgba(255, 255, 255, 0.15);
        }
        QListWidget, QTableWidget {
            background-color: rgba(255, 255, 255, 0.05);
            border: none;
            border-radius: 15px;
            padding: 10px;
        }
        QListWidget::item {
            background-color: rgba(255, 255, 255, 0.08);
            border-radius: 10px;
            padding: 15px;
            margin: 5px;
            border-left: 4px solid #f093fb;
            color: white;
        }
        QListWidget::item:hover {
            background-color: rgba(240, 147, 251, 0.2);
        }
        QListWidget::item:selected {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 rgba(240, 147, 251, 0.3), stop:1 rgba(245, 87, 108, 0.3));
        }
        QLabel {
            color: #ffffff;
        }
        QProgressBar {
            border: none;
            border-radius: 10px;
            background-color: rgba(255, 255, 255, 0.1);
            text-align: center;
            height: 20px;
            color: white;
        }
        QProgressBar::chunk {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #f093fb, stop:1 #f5576c);
            border-radius: 10px;
        }
        QScrollBar:vertical {
            background: rgba(255, 255, 255, 0.05);
            width: 12px;
            border-radius: 6px;
        }
        QScrollBar::handle:vertical {
            background: rgba(240, 147, 251, 0.5);
            border-radius: 6px;
        }
        QScrollBar::handle:vertical:hover {
            background: rgba(240, 147, 251, 0.8);
        }
        QComboBox::drop-down {
            border: none;
        }
        QDateTimeEdit::up-button, QDateTimeEdit::down-button {
            background: rgba(255, 255, 255, 0.1);
            border-radius: 3px;
        }
        """
    
    def _ocean_theme(self) -> str:
        """Ocean theme stylesheet"""
        return self._dark_theme().replace(
            "stop:0 #f093fb, stop:1 #f5576c",
            "stop:0 #64b2ff, stop:1 #1BFFFF"
        ).replace(
            "stop:0 #0f0c29, stop:0.5 #302b63, stop:1 #24243e",
            "stop:0 #000428, stop:0.5 #004e92, stop:1 #000428"
        )
    
    def _sunset_theme(self) -> str:
        """Sunset theme stylesheet"""
        return self._dark_theme().replace(
            "stop:0 #f093fb, stop:1 #f5576c",
            "stop:0 #FF512F, stop:1 #F09819"
        ).replace(
            "stop:0 #0f0c29, stop:0.5 #302b63, stop:1 #24243e",
            "stop:0 #1e3c72, stop:0.5 #2a5298, stop:1 #7e22ce"
        )
    
    def _forest_theme(self) -> str:
        """Forest theme stylesheet"""
        return self._dark_theme().replace(
            "stop:0 #f093fb, stop:1 #f5576c",
            "stop:0 #11998e, stop:1 #38ef7d"
        ).replace(
            "stop:0 #0f0c29, stop:0.5 #302b63, stop:1 #24243e",
            "stop:0 #134e5e, stop:0.5 #195542, stop:1 #134e5e"
        )
    
    def apply_theme(self, app: QApplication, theme: Theme = None):
        """Apply theme to application"""
        if theme:
            self.current_theme = theme
        
        stylesheet = self.themes[self.current_theme]
        # Native Windows controls can otherwise put light text on white fields.
        if self.current_theme != Theme.LIGHT:
            stylesheet += """
            QLineEdit, QTextEdit, QComboBox, QDateTimeEdit, QMenu,
            QComboBox QAbstractItemView, QCalendarWidget QAbstractItemView {
                background-color: #282842;
                color: #ffffff;
                selection-color: #ffffff;
                selection-background-color: #5350a5;
            }
            QListWidget, QTableWidget { background-color: #17172d; }
            QListWidget::item { background-color: #282842; }
            QMenu::item:selected { background-color: #5350a5; }
            QTabBar::tab { background-color: #242440; color: white; padding: 9px 18px; }
            QTabBar::tab:selected { background-color: #534d91; }
            QPushButton, QPushButton#secondary { color: #15132c; }
            QDateTimeEdit:disabled { color: #afafc4; }
            """
        else:
            stylesheet += """
            QDateTimeEdit, QMenu, QComboBox QAbstractItemView { background-color: white; color: #182d49; }
            QTabBar::tab { padding: 9px 18px; background-color: #e3e6f7; color: #182d49; }
            QTabBar::tab:selected { background-color: white; }
            """
        stylesheet += """
        QPushButton[compact="true"] { padding: 5px 12px; font-size: 10pt; border-radius: 7px; }
        QListWidget::item { padding: 0; margin: 4px; }
        QPushButton:focus, QCheckBox:focus { border: 2px solid #8167ca; }
        """
        app.setStyleSheet(stylesheet)
    
    def get_current_theme(self) -> Theme:
        """Get current theme"""
        return self.current_theme
