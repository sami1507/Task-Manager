"""
Main Window - Premium task manager interface

Author: Sami (@sami1507)
License: MIT
"""

from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QLabel, QListWidget, QListWidgetItem,
                             QTabWidget, QMessageBox, QFileDialog)
from PyQt6.QtCore import Qt, QTimer, QPropertyAnimation, QEasingCurve, QRect
from PyQt6.QtGui import QFont, QIcon
from datetime import datetime

from models.task import Task, TaskStatus, TaskPriority, TaskCategory
from models.user_stats import UserStats
from utils.data_manager import DataManager
from utils.theme_manager import ThemeManager, Theme
from utils.pomodoro_timer import PomodoroTimer

from ui.task_dialog import TaskDialog
from ui.stats_widget import StatsWidget
from ui.pomodoro_widget import PomodoroWidget
from ui.task_item_widget import TaskItemWidget

class MainWindow(QMainWindow):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TaskMaster Pro - Premium Task Manager")
        self.setMinimumSize(1200, 800)
        
        # Data
        self.data_manager = DataManager()
        self.tasks = self.data_manager.load_tasks()
        self.stats = self.data_manager.load_stats()
        self.theme_manager = ThemeManager()
        self.pomodoro = PomodoroTimer()
        
        # Setup UI
        self._setup_ui()
        self._load_tasks()
        
        # Auto-save timer
        self.save_timer = QTimer()
        self.save_timer.timeout.connect(self._auto_save)
        self.save_timer.start(30000)  # Save every 30 seconds
    
    def _setup_ui(self):
        """Setup the user interface"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # Header
        header = self._create_header()
        main_layout.addWidget(header)
        
        # Content area with tabs
        self.tabs = QTabWidget()
        self.tabs.setDocumentMode(True)
        
        # Tasks tab
        tasks_widget = self._create_tasks_tab()
        self.tabs.addTab(tasks_widget, "📋 Tasks")
        
        # Pomodoro tab
        self.pomodoro_widget = PomodoroWidget(self.pomodoro, self.tasks)
        self.pomodoro_widget.pomodoro_completed.connect(self._on_pomodoro_completed)
        self.tabs.addTab(self.pomodoro_widget, "🍅 Focus")
        
        # Stats tab
        stats_widget = StatsWidget(self.stats, self.tasks)
        self.stats_widget = stats_widget
        self.tabs.addTab(stats_widget, "📊 Analytics")
        
        main_layout.addWidget(self.tabs)
        
        # Quick stats footer
        footer = self._create_footer()
        main_layout.addWidget(footer)
    
    def _create_header(self) -> QWidget:
        """Create header with title and actions"""
        header = QWidget()
        layout = QHBoxLayout(header)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Title
        title = QLabel("✨ TaskMaster Pro")
        title.setFont(QFont("Segoe UI", 28, QFont.Weight.Bold))
        layout.addWidget(title)
        
        layout.addStretch()
        
        # Theme selector
        theme_btn = QPushButton("🎨 Theme")
        theme_btn.setObjectName("secondary")
        theme_btn.clicked.connect(self._show_theme_menu)
        layout.addWidget(theme_btn)
        
        # Export button
        export_btn = QPushButton("📤 Export")
        export_btn.setObjectName("secondary")
        export_btn.clicked.connect(self._export_tasks)
        layout.addWidget(export_btn)
        
        return header
    
    def _create_tasks_tab(self) -> QWidget:
        """Create tasks tab content"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setSpacing(15)
        
        # Action buttons
        actions_layout = QHBoxLayout()
        
        add_btn = QPushButton("➕ New Task")
        add_btn.clicked.connect(self._add_task)
        actions_layout.addWidget(add_btn)
        
        # Filter buttons
        all_btn = QPushButton("All")
        all_btn.setObjectName("secondary")
        all_btn.clicked.connect(lambda: self._filter_tasks(None))
        actions_layout.addWidget(all_btn)
        
        todo_btn = QPushButton("To Do")
        todo_btn.setObjectName("secondary")
        todo_btn.clicked.connect(lambda: self._filter_tasks(TaskStatus.TODO))
        actions_layout.addWidget(todo_btn)
        
        progress_btn = QPushButton("In Progress")
        progress_btn.setObjectName("secondary")
        progress_btn.clicked.connect(lambda: self._filter_tasks(TaskStatus.IN_PROGRESS))
        actions_layout.addWidget(progress_btn)
        
        completed_btn = QPushButton("Completed")
        completed_btn.setObjectName("secondary")
        completed_btn.clicked.connect(lambda: self._filter_tasks(TaskStatus.COMPLETED))
        actions_layout.addWidget(completed_btn)
        
        actions_layout.addStretch()
        layout.addLayout(actions_layout)
        
        # Task list
        self.task_list = QListWidget()
        self.task_list.setSpacing(5)
        layout.addWidget(self.task_list)
        
        return widget
    
    def _create_footer(self) -> QWidget:
        """Create footer with quick stats"""
        footer = QWidget()
        layout = QHBoxLayout(footer)
        
        # Level badge
        level_label = QLabel(f"⭐ Level {self.stats.level}")
        level_label.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        layout.addWidget(level_label)
        
        # XP
        xp_label = QLabel(f"✨ {self.stats.xp} XP")
        xp_label.setFont(QFont("Segoe UI", 11))
        layout.addWidget(xp_label)
        
        # Streak
        streak_label = QLabel(f"🔥 {self.stats.current_streak} day streak")
        streak_label.setFont(QFont("Segoe UI", 11))
        layout.addWidget(streak_label)
        
        layout.addStretch()
        
        # Task counts
        todo_count = len([t for t in self.tasks if t.status == TaskStatus.TODO])
        completed_count = len([t for t in self.tasks if t.status == TaskStatus.COMPLETED])
        
        todo_label = QLabel(f"📝 {todo_count} To Do")
        layout.addWidget(todo_label)
        
        completed_label = QLabel(f"✅ {completed_count} Completed")
        layout.addWidget(completed_label)
        
        return footer
    
    def _load_tasks(self):
        """Load tasks into list"""
        self.pomodoro_widget.refresh_tasks()
        self.task_list.clear()
        
        # Sort tasks: incomplete first, then by priority
        sorted_tasks = sorted(
            self.tasks,
            key=lambda t: (
                t.status == TaskStatus.COMPLETED,
                t.status == TaskStatus.ARCHIVED,
                -list(TaskPriority).index(t.priority)
            )
        )
        
        for task in sorted_tasks:
            self._add_task_to_list(task)
    
    def _add_task_to_list(self, task: Task):
        """Add task to list widget"""
        item = QListWidgetItem(self.task_list)
        task_widget = TaskItemWidget(task)
        task_widget.edit_clicked.connect(lambda t=task: self._edit_task(t))
        task_widget.delete_clicked.connect(lambda t=task: self._delete_task(t))
        task_widget.status_changed.connect(lambda t=task: self._on_task_status_changed(t))
        
        item.setSizeHint(task_widget.sizeHint())
        self.task_list.addItem(item)
        self.task_list.setItemWidget(item, task_widget)
    
    def _add_task(self):
        """Show dialog to add new task"""
        dialog = TaskDialog(self)
        if dialog.exec():
            task = dialog.get_task()
            self.tasks.append(task)
            self.stats.add_task_created()
            self._load_tasks()
            self._update_footer()
            if self._save_data():
                self._show_notification("Task created! +5 XP")
    
    def _edit_task(self, task: Task):
        """Edit existing task"""
        dialog = TaskDialog(self, task)
        if dialog.exec():
            updated_task = dialog.get_task()
            # Update task in list
            for i, t in enumerate(self.tasks):
                if t.id == task.id:
                    self.tasks[i] = updated_task
                    break
            self._load_tasks()
            self._save_data()
    
    def _delete_task(self, task: Task):
        """Delete task"""
        reply = QMessageBox.question(
            self, 'Delete Task',
            f'Are you sure you want to delete "{task.title}"?',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.tasks.remove(task)
            self._load_tasks()
            self._update_footer()
            self._save_data()
    
    def _on_task_status_changed(self, task: Task):
        """Handle task status change"""
        if task.status == TaskStatus.COMPLETED:
            task.mark_completed()
            self.stats.add_task_completed()
            self._show_notification(f"Task completed! +10 XP")
            self._check_achievements()
        
        self._load_tasks()
        self._update_footer()
        self._save_data()
    
    def _filter_tasks(self, status: TaskStatus = None):
        """Filter tasks by status"""
        for i in range(self.task_list.count()):
            item = self.task_list.item(i)
            widget = self.task_list.itemWidget(item)
            if status is None:
                item.setHidden(False)
            else:
                item.setHidden(widget.task.status != status)
    
    def _on_pomodoro_completed(self, task: Task):
        """Handle pomodoro completion"""
        if task:
            task.add_pomodoro()
        self.stats.add_pomodoro()
        if self._save_data():
            self._show_notification("Pomodoro completed! +15 XP")
        self._check_achievements()
    
    def _check_achievements(self):
        """Check for new achievements"""
        unlocked = [a for a in self.stats.achievements if a.unlocked]
        before_count = len(unlocked)
        
        self.stats._check_achievements()
        
        unlocked_after = [a for a in self.stats.achievements if a.unlocked]
        if len(unlocked_after) > before_count:
            new_achievements = unlocked_after[before_count:]
            for achievement in new_achievements:
                self._show_achievement_notification(achievement)
    
    def _show_achievement_notification(self, achievement):
        """Show achievement unlocked notification"""
        msg = QMessageBox(self)
        msg.setWindowTitle("🏆 Achievement Unlocked!")
        msg.setText(f"{achievement.icon} {achievement.name}")
        msg.setInformativeText(f"{achievement.description}\n\n+50 XP Bonus!")
        msg.setIcon(QMessageBox.Icon.Information)
        msg.exec()
    
    def _show_notification(self, message: str):
        """Show temporary notification"""
        # Update footer to show notification
        self._update_footer()
    
    def _update_footer(self):
        """Update footer stats"""
        # Recreate footer
        old_footer = self.centralWidget().layout().itemAt(2).widget()
        new_footer = self._create_footer()
        self.centralWidget().layout().replaceWidget(old_footer, new_footer)
        old_footer.deleteLater()
        
        # Update stats widget if visible
        if hasattr(self, 'stats_widget'):
            self.stats_widget.update_stats(self.stats, self.tasks)
    
    def _show_theme_menu(self):
        """Show theme selection menu"""
        from PyQt6.QtWidgets import QMenu
        from PyQt6.QtGui import QAction
        
        menu = QMenu(self)
        
        themes = [
            ("🌙 Dark", Theme.DARK),
            ("☀️ Light", Theme.LIGHT),
            ("🌊 Ocean", Theme.OCEAN),
            ("🌅 Sunset", Theme.SUNSET),
            ("🌲 Forest", Theme.FOREST),
        ]
        
        for name, theme in themes:
            action = QAction(name, self)
            action.triggered.connect(lambda checked, t=theme: self._change_theme(t))
            menu.addAction(action)
        
        menu.exec(self.sender().mapToGlobal(self.sender().rect().bottomLeft()))
    
    def _change_theme(self, theme: Theme):
        """Change application theme"""
        from PyQt6.QtWidgets import QApplication
        self.theme_manager.apply_theme(QApplication.instance(), theme)
    
    def _export_tasks(self):
        """Export tasks to CSV"""
        filename, _ = QFileDialog.getSaveFileName(
            self, "Export Tasks", "", "CSV Files (*.csv)"
        )
        
        if filename:
            self.data_manager.export_to_csv(self.tasks, filename)
            QMessageBox.information(self, "Success", "Tasks exported successfully!")
    
    def _auto_save(self):
        """Auto-save data"""
        self._save_data()
    
    def _save_data(self):
        """Save all data"""
        try:
            self.data_manager.save_tasks(self.tasks)
            self.data_manager.save_stats(self.stats)
        except (OSError, TypeError, ValueError):
            self.save_timer.stop()
            QMessageBox.warning(
                self, "Save incomplete",
                "Some changes could not be saved. Check free space and permissions, "
                "then try closing the window again. Keep it open until saving succeeds."
            )
            return False
        if not self.save_timer.isActive():
            self.save_timer.start(30000)
        return True
    
    def closeEvent(self, event):
        """Handle window close"""
        if self._save_data():
            event.accept()
        else:
            event.ignore()
