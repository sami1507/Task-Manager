"""
Pomodoro Timer - Focus timer with notifications
"""

from PyQt6.QtCore import QTimer, QObject, pyqtSignal
from datetime import datetime, timedelta

class PomodoroTimer(QObject):
    """Pomodoro timer for focused work sessions"""
    
    # Signals
    time_updated = pyqtSignal(int)  # Remaining seconds
    session_completed = pyqtSignal()  # Session finished
    break_completed = pyqtSignal()  # Break finished
    
    def __init__(self, work_duration: int = 25, short_break: int = 5, long_break: int = 15):
        super().__init__()
        self.work_duration = work_duration * 60  # Convert to seconds
        self.short_break_duration = short_break * 60
        self.long_break_duration = long_break * 60
        
        self.remaining_time = self.work_duration
        self.is_running = False
        self.is_break = False
        self.sessions_completed = 0
        
        self.timer = QTimer()
        self.timer.timeout.connect(self._tick)
        self.timer.setInterval(1000)  # 1 second
    
    def start(self):
        """Start the timer"""
        if not self.is_running:
            self.is_running = True
            self.timer.start()
    
    def pause(self):
        """Pause the timer"""
        if self.is_running:
            self.is_running = False
            self.timer.stop()
    
    def reset(self):
        """Reset the timer"""
        self.timer.stop()
        self.is_running = False
        self.is_break = False
        self.remaining_time = self.work_duration
        self.time_updated.emit(self.remaining_time)
    
    def skip(self):
        """Skip current session"""
        self._complete_session()
    
    def _tick(self):
        """Timer tick - decrease remaining time"""
        if self.remaining_time > 0:
            self.remaining_time -= 1
            self.time_updated.emit(self.remaining_time)
        else:
            self._complete_session()
    
    def _complete_session(self):
        """Handle session completion"""
        self.timer.stop()
        self.is_running = False
        
        if not self.is_break:
            # Work session completed
            self.sessions_completed += 1
            self.session_completed.emit()
            
            # Start break
            self.is_break = True
            if self.sessions_completed % 4 == 0:
                self.remaining_time = self.long_break_duration
            else:
                self.remaining_time = self.short_break_duration
        else:
            # Break completed
            self.break_completed.emit()
            self.is_break = False
            self.remaining_time = self.work_duration
        
        self.time_updated.emit(self.remaining_time)
    
    def get_time_string(self) -> str:
        """Get formatted time string (MM:SS)"""
        minutes = self.remaining_time // 60
        seconds = self.remaining_time % 60
        return f"{minutes:02d}:{seconds:02d}"
    
    def get_progress_percentage(self) -> float:
        """Get progress as percentage (0-100)"""
        total = self.work_duration if not self.is_break else (
            self.long_break_duration if self.sessions_completed % 4 == 0 
            else self.short_break_duration
        )
        return ((total - self.remaining_time) / total) * 100
    
    def is_work_session(self) -> bool:
        """Check if currently in work session"""
        return not self.is_break
    
    def get_session_type(self) -> str:
        """Get current session type"""
        if not self.is_break:
            return "Focus Time"
        elif self.sessions_completed % 4 == 0:
            return "Long Break"
        else:
            return "Short Break"
