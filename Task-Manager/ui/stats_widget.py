"""
Stats Widget - Analytics and gamification display
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QProgressBar, QGridLayout, QScrollArea, QFrame)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from typing import List
from datetime import datetime, timedelta

from models.task import Task, TaskStatus, TaskPriority
from models.user_stats import UserStats

class StatsWidget(QWidget):
    """Statistics and analytics widget"""
    
    def __init__(self, stats: UserStats, tasks: List[Task]):
        super().__init__()
        self.stats = stats
        self.tasks = tasks
        self._setup_ui()
    
    def _setup_ui(self):
        """Setup widget UI"""
        # Scroll area for content
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        
        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setSpacing(25)
        
        # Title
        title = QLabel("📊 Your Analytics")
        title.setFont(QFont("Segoe UI", 24, QFont.Weight.Bold))
        layout.addWidget(title)
        
        # Level and XP section
        level_section = self._create_level_section()
        layout.addWidget(level_section)
        
        # Stats grid
        stats_grid = self._create_stats_grid()
        layout.addWidget(stats_grid)
        
        # Achievements
        achievements_section = self._create_achievements_section()
        layout.addWidget(achievements_section)
        
        # Task breakdown
        breakdown_section = self._create_breakdown_section()
        layout.addWidget(breakdown_section)
        
        layout.addStretch()
        
        scroll.setWidget(content)
        
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.addWidget(scroll)
    
    def _create_level_section(self) -> QWidget:
        """Create level and XP section"""
        widget = QWidget()
        widget.setStyleSheet("background-color: rgba(255,255,255,0.05); border-radius: 15px; padding: 20px;")
        layout = QVBoxLayout(widget)
        
        # Level
        level_label = QLabel(f"⭐ Level {self.stats.level}")
        level_label.setFont(QFont("Segoe UI", 32, QFont.Weight.Bold))
        layout.addWidget(level_label)
        
        # XP Progress
        xp_needed = self.stats.level * 100
        xp_label = QLabel(f"{self.stats.xp} / {xp_needed} XP")
        xp_label.setFont(QFont("Segoe UI", 14))
        xp_label.setStyleSheet("opacity: 0.8;")
        layout.addWidget(xp_label)
        
        xp_bar = QProgressBar()
        xp_bar.setMaximum(xp_needed)
        xp_bar.setValue(self.stats.xp)
        xp_bar.setMinimumHeight(25)
        layout.addWidget(xp_bar)
        
        # Productivity score
        score = self.stats.get_productivity_score()
        score_label = QLabel(f"Productivity Score: {score}/100")
        score_label.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        layout.addWidget(score_label)
        
        score_bar = QProgressBar()
        score_bar.setMaximum(100)
        score_bar.setValue(score)
        score_bar.setMinimumHeight(20)
        layout.addWidget(score_bar)
        
        return widget
    
    def _create_stats_grid(self) -> QWidget:
        """Create statistics grid"""
        widget = QWidget()
        grid = QGridLayout(widget)
        grid.setSpacing(15)
        
        stats = [
            ("📝", "Tasks Created", self.stats.total_tasks_created),
            ("✅", "Tasks Completed", self.stats.total_tasks_completed),
            ("🍅", "Pomodoros", self.stats.total_pomodoros),
            ("🔥", "Current Streak", f"{self.stats.current_streak} days"),
            ("🏆", "Longest Streak", f"{self.stats.longest_streak} days"),
            ("📊", "Completion Rate", f"{self._get_completion_rate()}%"),
        ]
        
        for i, (icon, label, value) in enumerate(stats):
            stat_card = self._create_stat_card(icon, label, str(value))
            grid.addWidget(stat_card, i // 3, i % 3)
        
        return widget
    
    def _create_stat_card(self, icon: str, label: str, value: str) -> QWidget:
        """Create individual stat card"""
        card = QWidget()
        card.setStyleSheet("background-color: rgba(255,255,255,0.08); border-radius: 12px; padding: 15px;")
        layout = QVBoxLayout(card)
        
        icon_label = QLabel(icon)
        icon_label.setFont(QFont("Segoe UI", 24))
        icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(icon_label)
        
        value_label = QLabel(value)
        value_label.setFont(QFont("Segoe UI", 20, QFont.Weight.Bold))
        value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(value_label)
        
        label_widget = QLabel(label)
        label_widget.setFont(QFont("Segoe UI", 10))
        label_widget.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label_widget.setStyleSheet("opacity: 0.7;")
        layout.addWidget(label_widget)
        
        return card
    
    def _create_achievements_section(self) -> QWidget:
        """Create achievements section"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        title = QLabel("🏆 Achievements")
        title.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        layout.addWidget(title)
        
        # Achievement grid
        grid = QGridLayout()
        grid.setSpacing(10)
        
        unlocked = [a for a in self.stats.achievements if a.unlocked]
        total = len(self.stats.achievements)
        
        progress_label = QLabel(f"{len(unlocked)}/{total} Unlocked")
        progress_label.setFont(QFont("Segoe UI", 12))
        progress_label.setStyleSheet("opacity: 0.8;")
        layout.addWidget(progress_label)
        
        for i, achievement in enumerate(self.stats.achievements[:12]):  # Show first 12
            ach_widget = self._create_achievement_badge(achievement)
            grid.addWidget(ach_widget, i // 4, i % 4)
        
        layout.addLayout(grid)
        
        return widget
    
    def _create_achievement_badge(self, achievement) -> QWidget:
        """Create achievement badge"""
        badge = QWidget()
        if achievement.unlocked:
            badge.setStyleSheet("background-color: rgba(255,215,0,0.2); border-radius: 10px; padding: 10px;")
        else:
            badge.setStyleSheet("background-color: rgba(255,255,255,0.05); border-radius: 10px; padding: 10px; opacity: 0.5;")
        
        layout = QVBoxLayout(badge)
        
        icon = QLabel(achievement.icon)
        icon.setFont(QFont("Segoe UI", 28))
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(icon)
        
        name = QLabel(achievement.name)
        name.setFont(QFont("Segoe UI", 9, QFont.Weight.Bold))
        name.setAlignment(Qt.AlignmentFlag.AlignCenter)
        name.setWordWrap(True)
        layout.addWidget(name)
        
        if not achievement.unlocked:
            lock = QLabel("🔒")
            lock.setAlignment(Qt.AlignmentFlag.AlignCenter)
            layout.addWidget(lock)
        
        return badge
    
    def _create_breakdown_section(self) -> QWidget:
        """Create task breakdown section"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        title = QLabel("📈 Task Breakdown")
        title.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        layout.addWidget(title)
        
        # Priority breakdown
        priority_widget = QWidget()
        priority_layout = QVBoxLayout(priority_widget)
        
        for priority in TaskPriority:
            count = len([t for t in self.tasks if t.priority == priority])
            if count > 0:
                row = QHBoxLayout()
                
                priority_names = {
                    TaskPriority.URGENT: "🔴 Urgent",
                    TaskPriority.HIGH: "🟠 High",
                    TaskPriority.MEDIUM: "🟡 Medium",
                    TaskPriority.LOW: "🟢 Low"
                }
                
                label = QLabel(priority_names[priority])
                label.setMinimumWidth(100)
                row.addWidget(label)
                
                bar = QProgressBar()
                bar.setMaximum(len(self.tasks))
                bar.setValue(count)
                bar.setFormat(f"{count} tasks")
                row.addWidget(bar)
                
                priority_layout.addLayout(row)
        
        layout.addWidget(priority_widget)
        
        return widget
    
    def _get_completion_rate(self) -> int:
        """Calculate task completion rate"""
        if self.stats.total_tasks_created == 0:
            return 0
        return int((self.stats.total_tasks_completed / self.stats.total_tasks_created) * 100)
    
    def update_stats(self, stats: UserStats, tasks: List[Task]):
        """Update statistics"""
        self.stats = stats
        self.tasks = tasks
        # Recreate UI with new data
        for i in reversed(range(self.layout().count())): 
            self.layout().itemAt(i).widget().setParent(None)
        self._setup_ui()
