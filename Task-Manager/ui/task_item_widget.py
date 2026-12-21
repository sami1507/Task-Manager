"""
Task Item Widget - Beautiful task card display
"""

from PyQt6.QtWidgets import (QWidget, QHBoxLayout, QVBoxLayout, QLabel, 
                             QPushButton, QCheckBox, QSizePolicy)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont
from datetime import datetime

from models.task import Task, TaskPriority, TaskStatus

class TaskItemWidget(QWidget):
    """Custom widget for displaying task in list"""
    
    edit_clicked = pyqtSignal()
    delete_clicked = pyqtSignal()
    status_changed = pyqtSignal()
    
    def __init__(self, task: Task):
        super().__init__()
        self.task = task
        self._setup_ui()
    
    def _setup_ui(self):
        """Setup widget UI"""
        layout = QHBoxLayout(self)
        layout.setContentsMargins(15, 10, 15, 10)
        layout.setSpacing(15)
        
        # Checkbox
        self.checkbox = QCheckBox()
        self.checkbox.setAccessibleName(f"Complete {self.task.title}")
        self.checkbox.setChecked(self.task.status == TaskStatus.COMPLETED)
        self.checkbox.stateChanged.connect(self._on_checkbox_changed)
        layout.addWidget(self.checkbox)
        
        # Content
        content_layout = QVBoxLayout()
        content_layout.setSpacing(5)
        
        # Title row
        title_row = QHBoxLayout()
        
        # Priority indicator
        priority_colors = {
            TaskPriority.URGENT: "🔴",
            TaskPriority.HIGH: "🟠",
            TaskPriority.MEDIUM: "🟡",
            TaskPriority.LOW: "🟢"
        }
        priority_label = QLabel(priority_colors[self.task.priority])
        title_row.addWidget(priority_label)
        
        # Title
        title = QLabel(self.task.title)
        title.setTextFormat(Qt.TextFormat.PlainText)
        title.setToolTip(self.task.title)
        title.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        title.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)
        if self.task.status == TaskStatus.COMPLETED:
            title.setStyleSheet("text-decoration: line-through; opacity: 0.6;")
        title_row.addWidget(title, 1)
        
        # Category badge
        category_icons = {
            "work": "💼", "personal": "👤", "shopping": "🛒",
            "health": "💪", "learning": "📚", "finance": "💰",
            "home": "🏠", "other": "📌"
        }
        category_label = QLabel(f"{category_icons.get(self.task.category.value, '📌')} {self.task.category.value.title()}")
        category_label.setStyleSheet("background-color: rgba(255,255,255,0.1); padding: 4px 12px; border-radius: 12px; font-size: 9pt;")
        title_row.addWidget(category_label, 0, Qt.AlignmentFlag.AlignVCenter)
        
        content_layout.addLayout(title_row)
        
        # Description
        if self.task.description:
            desc = QLabel(self.task.description[:100] + "..." if len(self.task.description) > 100 else self.task.description)
            desc.setTextFormat(Qt.TextFormat.PlainText)
            desc.setStyleSheet("opacity: 0.7; font-size: 9pt;")
            desc.setWordWrap(True)
            content_layout.addWidget(desc)
        
        # Info row
        info_row = QHBoxLayout()
        
        # Due date
        if self.task.due_date:
            due_text = self.task.due_date.strftime("%b %d, %Y %I:%M %p")
            is_overdue = self.task.is_overdue()
            due_label = QLabel(f"⏰ {due_text}")
            if is_overdue:
                due_label.setStyleSheet("color: #ff4444; font-weight: bold;")
            else:
                due_label.setStyleSheet("opacity: 0.8; font-size: 9pt;")
            info_row.addWidget(due_label)
        
        # Pomodoros
        if self.task.pomodoro_count > 0:
            pomodoro_label = QLabel(f"🍅 {self.task.pomodoro_count}")
            pomodoro_label.setStyleSheet("opacity: 0.8; font-size: 9pt;")
            info_row.addWidget(pomodoro_label)
        
        # Tags
        if self.task.tags:
            tags_text = " ".join([f"#{tag}" for tag in self.task.tags[:3]])
            tags_label = QLabel(tags_text)
            tags_label.setStyleSheet("opacity: 0.6; font-size: 9pt; font-style: italic;")
            info_row.addWidget(tags_label)
        
        info_row.addStretch()
        content_layout.addLayout(info_row)
        
        layout.addLayout(content_layout, stretch=1)
        
        # Action buttons
        actions_layout = QVBoxLayout()
        actions_layout.setSpacing(5)
        
        edit_btn = QPushButton("Edit")
        edit_btn.setProperty("compact", True)
        edit_btn.setObjectName("secondary")
        edit_btn.clicked.connect(lambda: self.edit_clicked.emit())
        actions_layout.addWidget(edit_btn)
        
        delete_btn = QPushButton("Delete")
        delete_btn.setProperty("compact", True)
        delete_btn.setObjectName("secondary")
        delete_btn.clicked.connect(lambda: self.delete_clicked.emit())
        actions_layout.addWidget(delete_btn)
        
        layout.addLayout(actions_layout)
    
    def _on_checkbox_changed(self, state):
        """Handle checkbox state change"""
        if state == Qt.CheckState.Checked.value:
            self.task.status = TaskStatus.COMPLETED
        else:
            self.task.status = TaskStatus.TODO
        
        self.status_changed.emit()
