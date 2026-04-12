"""
User statistics and gamification model
"""

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import List, Dict, Optional

@dataclass
class Achievement:
    """Achievement badge"""
    id: str
    name: str
    description: str
    icon: str
    unlocked: bool = False
    unlocked_at: Optional[datetime] = None

@dataclass
class UserStats:
    """User statistics for gamification"""
    total_tasks_completed: int = 0
    total_tasks_created: int = 0
    total_pomodoros: int = 0
    current_streak: int = 0
    longest_streak: int = 0
    last_activity_date: Optional[datetime] = None
    achievements: List[Achievement] = field(default_factory=list)
    productivity_score: int = 0
    level: int = 1
    xp: int = 0
    
    def __post_init__(self):
        """Initialize achievements"""
        if not self.achievements:
            self.achievements = self._create_achievements()
    
    def _create_achievements(self) -> List[Achievement]:
        """Create all available achievements"""
        return [
            Achievement("first_task", "First Steps", "Complete your first task", "🎯"),
            Achievement("task_10", "Getting Started", "Complete 10 tasks", "⭐"),
            Achievement("task_50", "Task Master", "Complete 50 tasks", "🏆"),
            Achievement("task_100", "Century", "Complete 100 tasks", "💯"),
            Achievement("task_500", "Legend", "Complete 500 tasks", "👑"),
            Achievement("streak_7", "Week Warrior", "7-day streak", "🔥"),
            Achievement("streak_30", "Monthly Master", "30-day streak", "📅"),
            Achievement("pomodoro_10", "Focus Beginner", "Complete 10 pomodoros", "🍅"),
            Achievement("pomodoro_100", "Focus Master", "Complete 100 pomodoros", "🎯"),
            Achievement("early_bird", "Early Bird", "Complete task before 8 AM", "🌅"),
            Achievement("night_owl", "Night Owl", "Complete task after 10 PM", "🦉"),
            Achievement("speedster", "Speedster", "Complete 10 tasks in one day", "⚡"),
        ]
    
    def add_task_completed(self):
        """Track task completion"""
        self.total_tasks_completed += 1
        self._update_streak()
        self._add_xp(10)
        self._check_achievements()
    
    def add_task_created(self):
        """Track task creation"""
        self.total_tasks_created += 1
        self._add_xp(5)
    
    def add_pomodoro(self):
        """Track pomodoro completion"""
        self.total_pomodoros += 1
        self._add_xp(15)
        self._check_achievements()
    
    def _update_streak(self):
        """Update streak counter"""
        today = datetime.now().date()
        if self.last_activity_date:
            last_date = self.last_activity_date.date()
            if last_date == today:
                return  # Already counted today
            elif last_date == today - timedelta(days=1):
                self.current_streak += 1
            else:
                self.current_streak = 1
        else:
            self.current_streak = 1
        
        self.last_activity_date = datetime.now()
        if self.current_streak > self.longest_streak:
            self.longest_streak = self.current_streak
        
        self._check_achievements()
    
    def _add_xp(self, amount: int):
        """Add XP and check for level up"""
        self.xp += amount
        xp_needed = self.level * 100
        if self.xp >= xp_needed:
            self.level += 1
            self.xp -= xp_needed
    
    def _check_achievements(self):
        """Check and unlock achievements"""
        for achievement in self.achievements:
            if achievement.unlocked:
                continue
            
            if achievement.id == "first_task" and self.total_tasks_completed >= 1:
                self._unlock_achievement(achievement)
            elif achievement.id == "task_10" and self.total_tasks_completed >= 10:
                self._unlock_achievement(achievement)
            elif achievement.id == "task_50" and self.total_tasks_completed >= 50:
                self._unlock_achievement(achievement)
            elif achievement.id == "task_100" and self.total_tasks_completed >= 100:
                self._unlock_achievement(achievement)
            elif achievement.id == "task_500" and self.total_tasks_completed >= 500:
                self._unlock_achievement(achievement)
            elif achievement.id == "streak_7" and self.current_streak >= 7:
                self._unlock_achievement(achievement)
            elif achievement.id == "streak_30" and self.current_streak >= 30:
                self._unlock_achievement(achievement)
            elif achievement.id == "pomodoro_10" and self.total_pomodoros >= 10:
                self._unlock_achievement(achievement)
            elif achievement.id == "pomodoro_100" and self.total_pomodoros >= 100:
                self._unlock_achievement(achievement)
    
    def _unlock_achievement(self, achievement: Achievement):
        """Unlock an achievement"""
        achievement.unlocked = True
        achievement.unlocked_at = datetime.now()
        self._add_xp(50)  # Bonus XP for achievement
    
    def get_productivity_score(self) -> int:
        """Calculate productivity score (0-100)"""
        score = 0
        score += min(self.total_tasks_completed * 2, 40)  # Max 40 points
        score += min(self.current_streak * 5, 30)  # Max 30 points
        score += min(self.total_pomodoros, 20)  # Max 20 points
        unlocked = sum(1 for a in self.achievements if a.unlocked)
        score += min(unlocked * 2, 10)  # Max 10 points
        return min(score, 100)
