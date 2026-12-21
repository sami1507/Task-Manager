"""
Pomodoro Widget - Focus timer interface
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QProgressBar, QComboBox, QListWidget)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont
from typing import List

from models.task import Task, TaskStatus
from utils.pomodoro_timer import PomodoroTimer

class PomodoroWidget(QWidget):
    """Pomodoro timer widget"""
    
    pomodoro_completed = pyqtSignal(object)  # Optional task, including a focus session without one
    
    def __init__(self, pomodoro: PomodoroTimer, tasks: List[Task]):
        super().__init__()
        self.pomodoro = pomodoro
        self.tasks = tasks
        self.selected_task = None
        
        # Connect signals
        self.pomodoro.time_updated.connect(self._update_display)
        self.pomodoro.session_completed.connect(self._on_session_completed)
        self.pomodoro.break_completed.connect(self._on_break_completed)
        
        self._setup_ui()
        self._update_display(self.pomodoro.remaining_time)
    
    def _setup_ui(self):
        """Setup widget UI"""
        layout = QVBoxLayout(self)
        layout.setSpacing(30)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Title
        title = QLabel("🍅 Pomodoro Focus Timer")
        title.setFont(QFont("Segoe UI", 24, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)
        
        # Session type
        self.session_label = QLabel("Focus Time")
        self.session_label.setFont(QFont("Segoe UI", 16))
        self.session_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.session_label.setStyleSheet("opacity: 0.8;")
        layout.addWidget(self.session_label)
        
        # Timer display
        self.time_label = QLabel("25:00")
        self.time_label.setFont(QFont("Segoe UI", 72, QFont.Weight.Bold))
        self.time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.time_label)
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setMaximum(100)
        self.progress_bar.setValue(0)
        self.progress_bar.setTextVisible(False)
        self.progress_bar.setMinimumHeight(30)
        layout.addWidget(self.progress_bar)
        
        # Task selector
        task_layout = QVBoxLayout()
        task_label = QLabel("Working on:")
        task_label.setFont(QFont("Segoe UI", 12))
        task_layout.addWidget(task_label)
        
        self.task_combo = QComboBox()
        self.task_combo.addItem("No task selected")
        self.refresh_tasks()
        self.task_combo.currentIndexChanged.connect(self._on_task_selected)
        task_layout.addWidget(self.task_combo)
        
        layout.addLayout(task_layout)
        
        # Control buttons
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(15)
        
        self.start_btn = QPushButton("▶️ Start")
        self.start_btn.setMinimumHeight(50)
        self.start_btn.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        self.start_btn.clicked.connect(self._toggle_timer)
        buttons_layout.addWidget(self.start_btn)
        
        reset_btn = QPushButton("🔄 Reset")
        reset_btn.setObjectName("secondary")
        reset_btn.setMinimumHeight(50)
        reset_btn.setFont(QFont("Segoe UI", 14))
        reset_btn.clicked.connect(self._reset_timer)
        buttons_layout.addWidget(reset_btn)
        
        skip_btn = QPushButton("⏭️ Skip")
        skip_btn.setObjectName("secondary")
        skip_btn.setMinimumHeight(50)
        skip_btn.setFont(QFont("Segoe UI", 14))
        skip_btn.clicked.connect(self._skip_session)
        buttons_layout.addWidget(skip_btn)
        
        layout.addLayout(buttons_layout)
        
        # Stats
        stats_layout = QHBoxLayout()
        
        self.sessions_label = QLabel(f"Sessions: {self.pomodoro.sessions_completed}")
        self.sessions_label.setFont(QFont("Segoe UI", 12))
        stats_layout.addWidget(self.sessions_label)
        
        stats_layout.addStretch()
        
        if self.selected_task:
            task_pomodoros = QLabel(f"Task Pomodoros: {self.selected_task.pomodoro_count}")
            task_pomodoros.setFont(QFont("Segoe UI", 12))
            stats_layout.addWidget(task_pomodoros)
        
        layout.addLayout(stats_layout)
        
        layout.addStretch()
    
    def refresh_tasks(self):
        """Load incomplete tasks into combo"""
        selected_id = self.selected_task.id if self.selected_task else None
        self.task_combo.clear()
        self.task_combo.addItem("No task selected")
        
        incomplete_tasks = [t for t in self.tasks if t.status != TaskStatus.COMPLETED]
        for task in incomplete_tasks:
            self.task_combo.addItem(f"{task.title}", task)
            if task.id == selected_id:
                self.task_combo.setCurrentIndex(self.task_combo.count() - 1)
    
    def _on_task_selected(self, index):
        """Handle task selection"""
        if index > 0:
            self.selected_task = self.task_combo.itemData(index)
        else:
            self.selected_task = None
    
    def _toggle_timer(self):
        """Start/pause timer"""
        if self.pomodoro.is_running:
            self.pomodoro.pause()
            self.start_btn.setText("▶️ Resume")
        else:
            self.pomodoro.start()
            self.start_btn.setText("⏸️ Pause")
    
    def _reset_timer(self):
        """Reset timer"""
        self.pomodoro.reset()
        self.start_btn.setText("▶️ Start")
        self._update_display(self.pomodoro.remaining_time)
    
    def _skip_session(self):
        """Skip current session"""
        self.pomodoro.skip()
        self.start_btn.setText("▶️ Start")
    
    def _update_display(self, remaining_seconds):
        """Update timer display"""
        self.time_label.setText(self.pomodoro.get_time_string())
        self.progress_bar.setValue(int(self.pomodoro.get_progress_percentage()))
        self.session_label.setText(self.pomodoro.get_session_type())
        self.sessions_label.setText(f"Sessions: {self.pomodoro.sessions_completed}")
        
        # Change colors based on session type
        if self.pomodoro.is_work_session():
            self.time_label.setStyleSheet("color: #f5576c;")
        else:
            self.time_label.setStyleSheet("color: #4facfe;")
    
    def _on_session_completed(self):
        """Handle work session completion"""
        self.start_btn.setText("▶️ Start Break")
        self.pomodoro_completed.emit(self.selected_task)
    
    def _on_break_completed(self):
        """Handle break completion"""
        self.start_btn.setText("▶️ Start Focus")
