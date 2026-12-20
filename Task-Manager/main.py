"""
TaskMaster Pro - Premium Task Manager
A beautiful task management application with gamification and Pomodoro timer

Author: Sami (@sami1507)
License: MIT
"""

from pathlib import Path
import sys
from PyQt6.QtWidgets import QApplication, QMessageBox
from PyQt6.QtCore import QLockFile, Qt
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
        folder = Path("data")
        folder.mkdir(exist_ok=True)
        # Hold the lock across startup recovery and the event loop.
        lock = QLockFile(str(folder.resolve() / "taskmaster.lock"))
        lock.setStaleLockTime(0)
        if not lock.tryLock(0):
            QMessageBox.warning(
                None, "TaskMaster data in use",
                "Close other instances and check write permissions before reopening."
            )
            return
        window = MainWindow()
    except (OSError, ValueError) as exc:
        QMessageBox.critical(
            None, "TaskMaster could not open your data",
            f"{exc}\n\nBack up the entire data folder, including any pending save, "
            "restore a valid copy and reopen TaskMaster."
        )
        sys.exit(1)
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
