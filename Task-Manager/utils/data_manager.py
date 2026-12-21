"""
Data Manager - Handles task persistence and data operations
"""

import hashlib
import json
import os
import tempfile
from typing import List, Optional
from datetime import datetime
from models.task import Task, TaskStatus
from models.user_stats import UserStats

def _save_json(path, data):
    # Write in the same directory so replacement cannot cross filesystems.
    with tempfile.NamedTemporaryFile(
        "w", encoding="utf-8", dir=os.path.dirname(path), delete=False
    ) as stream:
        try:
            json.dump(data, stream, indent=2, ensure_ascii=False)
            stream.flush()
            os.fsync(stream.fileno())
        except BaseException:
            stream.close()
            os.unlink(stream.name)
            raise
    try:
        os.replace(stream.name, path)
    except OSError:
        os.unlink(stream.name)
        raise


class DataManager:
    """Manages task data persistence"""
    
    def __init__(self, data_dir: str = "data"):
        self.data_dir = data_dir
        self.tasks_file = os.path.join(data_dir, "tasks.json")
        self.stats_file = os.path.join(data_dir, "stats.json")
        self.journal_file = os.path.join(data_dir, "pending-save.json")
        self._ensure_data_dir()
        self._recover()
    
    def _ensure_data_dir(self):
        """Create data directory if it doesn't exist"""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
    
    @staticmethod
    def _checksum(pair):
        raw = json.dumps(pair, ensure_ascii=False, sort_keys=True).encode("utf-8")
        return hashlib.sha256(raw).hexdigest()

    def _finish_save(self, pair):
        # Repeating these replacements writes the same snapshots, never another XP increment.
        _save_json(self.tasks_file, pair["tasks"])
        _save_json(self.stats_file, pair["stats"])
        os.unlink(self.journal_file)

    def _recover(self):
        try:
            with open(self.journal_file, encoding="utf-8") as stream:
                journal = json.load(stream)
        except FileNotFoundError:
            return
        try:
            pair = journal["pair"]
            if (journal["version"] != 1 or not isinstance(pair["tasks"], list)
                    or not isinstance(pair["stats"], dict)
                    or journal["checksum"] != self._checksum(pair)):
                raise ValueError("Invalid recovery record")
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"Cannot recover {self.journal_file}") from exc
        self._finish_save(pair)

    def save_all(self, tasks: List[Task], stats: UserStats):
        """Commit one recoverable snapshot before replacing either legacy file."""
        pair = {"tasks": [task.to_dict() for task in tasks], "stats": self._stats_data(stats)}
        _save_json(self.journal_file, {
            "version": 1, "pair": pair, "checksum": self._checksum(pair)
        })
        self._finish_save(pair)

    def save_tasks(self, tasks: List[Task]):
        """Save tasks to file"""
        data = [task.to_dict() for task in tasks]
        _save_json(self.tasks_file, data)
    
    def load_tasks(self) -> List[Task]:
        """Load tasks from file"""
        if not os.path.exists(self.tasks_file):
            return []
        
        try:
            with open(self.tasks_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                if not isinstance(data, list):
                    raise ValueError("Expected a list of tasks")
                return [Task.from_dict(task_data) for task_data in data]
        except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
            raise ValueError(f"Cannot read {self.tasks_file}") from exc
    
    def save_stats(self, stats: UserStats):
        """Save user statistics"""
        _save_json(self.stats_file, self._stats_data(stats))

    @staticmethod
    def _stats_data(stats):
        return {
            'total_tasks_completed': stats.total_tasks_completed,
            'total_tasks_created': stats.total_tasks_created,
            'total_pomodoros': stats.total_pomodoros,
            'current_streak': stats.current_streak,
            'longest_streak': stats.longest_streak,
            'last_activity_date': stats.last_activity_date.isoformat() if stats.last_activity_date else None,
            'productivity_score': stats.productivity_score,
            'level': stats.level,
            'xp': stats.xp,
            'achievements': [
                {
                    'id': a.id,
                    'name': a.name,
                    'description': a.description,
                    'icon': a.icon,
                    'unlocked': a.unlocked,
                    'unlocked_at': a.unlocked_at.isoformat() if a.unlocked_at else None
                }
                for a in stats.achievements
            ]
        }
    
    def load_stats(self) -> UserStats:
        """Load user statistics"""
        if not os.path.exists(self.stats_file):
            return UserStats()
        
        try:
            with open(self.stats_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                stats = UserStats()
                stats.total_tasks_completed = data.get('total_tasks_completed', 0)
                stats.total_tasks_created = data.get('total_tasks_created', 0)
                stats.total_pomodoros = data.get('total_pomodoros', 0)
                stats.current_streak = data.get('current_streak', 0)
                stats.longest_streak = data.get('longest_streak', 0)
                stats.productivity_score = data.get('productivity_score', 0)
                stats.level = data.get('level', 1)
                stats.xp = data.get('xp', 0)
                
                if data.get('last_activity_date'):
                    stats.last_activity_date = datetime.fromisoformat(data['last_activity_date'])
                
                # Load achievements
                for ach_data in data.get('achievements', []):
                    for achievement in stats.achievements:
                        if achievement.id == ach_data['id']:
                            achievement.unlocked = ach_data.get('unlocked', False)
                            if ach_data.get('unlocked_at'):
                                achievement.unlocked_at = datetime.fromisoformat(ach_data['unlocked_at'])
                
                return stats
        except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
            raise ValueError(f"Cannot read {self.stats_file}") from exc
    
    def export_to_csv(self, tasks: List[Task], filename: str):
        """Export tasks to CSV"""
        import csv
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Title', 'Description', 'Priority', 'Status', 'Category', 
                           'Due Date', 'Created', 'Completed', 'Tags', 'Pomodoros'])
            
            for task in tasks:
                writer.writerow([
                    task.title,
                    task.description,
                    task.priority.value,
                    task.status.value,
                    task.category.value,
                    task.due_date.strftime('%Y-%m-%d %H:%M') if task.due_date else '',
                    task.created_at.strftime('%Y-%m-%d %H:%M'),
                    task.completed_at.strftime('%Y-%m-%d %H:%M') if task.completed_at else '',
                    ', '.join(task.tags),
                    task.pomodoro_count
                ])
    
    def get_tasks_by_status(self, tasks: List[Task], status: TaskStatus) -> List[Task]:
        """Filter tasks by status"""
        return [task for task in tasks if task.status == status]
    
    def get_overdue_tasks(self, tasks: List[Task]) -> List[Task]:
        """Get overdue tasks"""
        return [task for task in tasks if task.is_overdue()]
    
    def get_today_tasks(self, tasks: List[Task]) -> List[Task]:
        """Get tasks due today"""
        today = datetime.now().date()
        return [task for task in tasks 
                if task.due_date and task.due_date.date() == today 
                and task.status != TaskStatus.COMPLETED]
