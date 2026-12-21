"""
Task Dialog - Create/Edit task dialog
"""

from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QTextEdit, QComboBox, QPushButton,
                             QDateTimeEdit, QWidget, QCheckBox)
from PyQt6.QtCore import Qt, QDateTime
from PyQt6.QtGui import QFont
from datetime import datetime

from models.task import Task, TaskPriority, TaskStatus, TaskCategory

class TaskDialog(QDialog):
    """Dialog for creating/editing tasks"""
    
    def __init__(self, parent=None, task: Task = None):
        super().__init__(parent)
        self.task = task
        self.setWindowTitle("Edit Task" if task else "New Task")
        self.setMinimumWidth(500)
        self.setModal(True)
        
        self._setup_ui()
        
        if task:
            self._load_task_data()
    
    def _setup_ui(self):
        """Setup dialog UI"""
        layout = QVBoxLayout(self)
        layout.setSpacing(15)
        
        # Title
        title_label = QLabel("📝 Task Details")
        title_label.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        layout.addWidget(title_label)
        
        # Task title
        layout.addWidget(QLabel("Title:"))
        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Enter task title...")
        layout.addWidget(self.title_input)
        
        # Description
        layout.addWidget(QLabel("Description:"))
        self.description_input = QTextEdit()
        self.description_input.setPlaceholderText("Enter task description...")
        self.description_input.setMaximumHeight(100)
        layout.addWidget(self.description_input)
        
        # Priority and Category row
        row1 = QHBoxLayout()
        
        priority_widget = QWidget()
        priority_layout = QVBoxLayout(priority_widget)
        priority_layout.setContentsMargins(0, 0, 0, 0)
        priority_layout.addWidget(QLabel("Priority:"))
        self.priority_combo = QComboBox()
        self.priority_combo.addItems([
            "🔴 Urgent",
            "🟠 High",
            "🟡 Medium",
            "🟢 Low"
        ])
        self.priority_combo.setCurrentIndex(2)  # Medium by default
        priority_layout.addWidget(self.priority_combo)
        row1.addWidget(priority_widget)
        
        category_widget = QWidget()
        category_layout = QVBoxLayout(category_widget)
        category_layout.setContentsMargins(0, 0, 0, 0)
        category_layout.addWidget(QLabel("Category:"))
        self.category_combo = QComboBox()
        self.category_combo.addItems([
            "💼 Work",
            "👤 Personal",
            "🛒 Shopping",
            "💪 Health",
            "📚 Learning",
            "💰 Finance",
            "🏠 Home",
            "📌 Other"
        ])
        category_layout.addWidget(self.category_combo)
        row1.addWidget(category_widget)
        
        layout.addLayout(row1)
        
        # Status and Due Date row
        row2 = QHBoxLayout()
        
        status_widget = QWidget()
        status_layout = QVBoxLayout(status_widget)
        status_layout.setContentsMargins(0, 0, 0, 0)
        status_layout.addWidget(QLabel("Status:"))
        self.status_combo = QComboBox()
        self.status_combo.addItems([
            "📋 To Do",
            "⚡ In Progress",
            "✅ Completed",
            "📦 Archived"
        ])
        status_layout.addWidget(self.status_combo)
        row2.addWidget(status_widget)
        
        due_widget = QWidget()
        due_layout = QVBoxLayout(due_widget)
        due_layout.setContentsMargins(0, 0, 0, 0)
        self.has_due_date = QCheckBox("Due date")
        due_layout.addWidget(self.has_due_date)
        self.due_date_input = QDateTimeEdit()
        self.due_date_input.setCalendarPopup(True)
        self.due_date_input.setDateTime(QDateTime.currentDateTime())
        self.due_date_input.setEnabled(False)
        self.has_due_date.toggled.connect(self.due_date_input.setEnabled)
        due_layout.addWidget(self.due_date_input)
        row2.addWidget(due_widget)
        
        layout.addLayout(row2)
        
        # Estimated time
        layout.addWidget(QLabel("Estimated Time (minutes):"))
        self.time_input = QLineEdit()
        self.time_input.setPlaceholderText("e.g., 30")
        layout.addWidget(self.time_input)
        
        # Tags
        layout.addWidget(QLabel("Tags (comma-separated):"))
        self.tags_input = QLineEdit()
        self.tags_input.setPlaceholderText("e.g., urgent, important, work")
        layout.addWidget(self.tags_input)
        
        self.feedback = QLabel()
        self.feedback.setWordWrap(True)
        self.feedback.hide()
        layout.addWidget(self.feedback)

        # Buttons
        buttons_layout = QHBoxLayout()
        buttons_layout.addStretch()
        
        cancel_btn = QPushButton("Cancel")
        cancel_btn.setObjectName("secondary")
        cancel_btn.clicked.connect(self.reject)
        buttons_layout.addWidget(cancel_btn)
        
        save_btn = QPushButton("💾 Save Task")
        save_btn.clicked.connect(self.accept)
        buttons_layout.addWidget(save_btn)
        
        layout.addLayout(buttons_layout)
    
    def accept(self):
        value = self.time_input.text().strip()
        if not self.title_input.text().strip():
            self.feedback.setText("Enter a title before saving.")
            self.title_input.setFocus()
        elif value and (not value.isdecimal() or len(value) > 9):
            self.feedback.setText("Use whole minutes (up to 9 digits) or leave the estimate blank.")
            self.time_input.setFocus()
        else:
            super().accept()
            return
        self.feedback.show()

    def _load_task_data(self):
        """Load task data into form"""
        self.title_input.setText(self.task.title)
        self.description_input.setPlainText(self.task.description)
        
        # Priority
        priority_map = {
            TaskPriority.URGENT: 0,
            TaskPriority.HIGH: 1,
            TaskPriority.MEDIUM: 2,
            TaskPriority.LOW: 3
        }
        self.priority_combo.setCurrentIndex(priority_map[self.task.priority])
        
        # Category
        category_map = {
            TaskCategory.WORK: 0,
            TaskCategory.PERSONAL: 1,
            TaskCategory.SHOPPING: 2,
            TaskCategory.HEALTH: 3,
            TaskCategory.LEARNING: 4,
            TaskCategory.FINANCE: 5,
            TaskCategory.HOME: 6,
            TaskCategory.OTHER: 7
        }
        self.category_combo.setCurrentIndex(category_map[self.task.category])
        
        # Status
        status_map = {
            TaskStatus.TODO: 0,
            TaskStatus.IN_PROGRESS: 1,
            TaskStatus.COMPLETED: 2,
            TaskStatus.ARCHIVED: 3
        }
        self.status_combo.setCurrentIndex(status_map[self.task.status])
        
        # Due date
        if self.task.due_date:
            self.has_due_date.setChecked(True)
            self.due_date_input.setDateTime(QDateTime(self.task.due_date))
        
        # Estimated time
        if self.task.estimated_time:
            self.time_input.setText(str(self.task.estimated_time))
        
        # Tags
        if self.task.tags:
            self.tags_input.setText(", ".join(self.task.tags))
    
    def get_task(self) -> Task:
        """Get task from form data"""
        # Priority mapping
        priority_values = [TaskPriority.URGENT, TaskPriority.HIGH, 
                          TaskPriority.MEDIUM, TaskPriority.LOW]
        priority = priority_values[self.priority_combo.currentIndex()]
        
        # Category mapping
        category_values = [TaskCategory.WORK, TaskCategory.PERSONAL,
                          TaskCategory.SHOPPING, TaskCategory.HEALTH,
                          TaskCategory.LEARNING, TaskCategory.FINANCE,
                          TaskCategory.HOME, TaskCategory.OTHER]
        category = category_values[self.category_combo.currentIndex()]
        
        # Status mapping
        status_values = [TaskStatus.TODO, TaskStatus.IN_PROGRESS,
                        TaskStatus.COMPLETED, TaskStatus.ARCHIVED]
        status = status_values[self.status_combo.currentIndex()]
        
        # Tags
        tags_text = self.tags_input.text().strip()
        tags = [tag.strip() for tag in tags_text.split(",")] if tags_text else []
        
        # Estimated time
        estimated_time = int(self.time_input.text().strip() or "0")
        due = self.due_date_input.dateTime().toPyDateTime() if self.has_due_date.isChecked() else None
        
        if self.task:
            # Update existing task
            self.task.title = self.title_input.text().strip()
            self.task.description = self.description_input.toPlainText()
            self.task.priority = priority
            self.task.category = category
            self.task.status = status
            self.task.due_date = due
            self.task.tags = tags
            self.task.estimated_time = estimated_time
            self.task.updated_at = datetime.now()
            return self.task
        else:
            # Create new task
            return Task(
                title=self.title_input.text().strip(),
                description=self.description_input.toPlainText(),
                priority=priority,
                category=category,
                status=status,
                due_date=due,
                tags=tags,
                estimated_time=estimated_time
            )
