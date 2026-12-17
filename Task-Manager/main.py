"""
TaskMaster Pro - Premium Task Manager
A beautiful task management application with gamification and Pomodoro timer

Author: Sami (@sami1507)
License: MIT
"""

import sys
from PyQt6.QtWidgets import QApplication, QMessageBox
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QFontDatabase
from ui.main_window import MainWindow
from utils.theme_manager import ThemeManager

def main():
    """Initialize and run the application"""
    app = QApplication(sys.argv)
    app.setApplicationName("TaskMaster Pro")
    app.setOrganizationName("TaskMaster")
    
    # Set default font
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    
    # Initialize theme
    theme_manager = ThemeManager()
    theme_manager.apply_theme(app)
    
    # Create and show main window
    try:
        window = MainWindow()
    except (OSError, ValueError) as exc:
        QMessageBox.critical(
            None, "TaskMaster could not open your data",
            f"{exc}\n\nYour files have been left unchanged. Back up the data folder, "
            "restore a valid copy and reopen TaskMaster."
        )
        sys.exit(1)
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
