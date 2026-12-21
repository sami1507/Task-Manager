"""
Task data model with all properties
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, List
from enum import Enum
import uuid

class TaskPriority(Enum):
    """Task priority levels"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"

class TaskStatus(Enum):
    """Task status"""
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    ARCHIVED = "archived"

class TaskCategory(Enum):
    """Task categories"""
    WORK = "work"
    PERSONAL = "personal"
    SHOPPING = "shopping"
    HEALTH = "health"
    LEARNING = "learning"
    FINANCE = "finance"
    HOME = "home"
    OTHER = "other"

@dataclass
class Task:
    """Task model with all properties"""
    title: str
    description: str = ""
    priority: TaskPriority = TaskPriority.MEDIUM
    status: TaskStatus = TaskStatus.TODO
    category: TaskCategory = TaskCategory.OTHER
    due_date: Optional[datetime] = None
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
    completed_at: Optional[datetime] = None
    tags: List[str] = field(default_factory=list)
    subtasks: List[str] = field(default_factory=list)
    pomodoro_count: int = 0
    estimated_time: int = 0  # in minutes
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    
    completion_credited: bool = False

    def to_dict(self) -> dict:
        """Convert task to dictionary"""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'priority': self.priority.value,
            'status': self.status.value,
            'category': self.category.value,
            'due_date': self.due_date.isoformat() if self.due_date else None,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'completed_at': self.completed_at.isoformat() if self.completed_at else None,
            'tags': self.tags,
            'subtasks': self.subtasks,
            'pomodoro_count': self.pomodoro_count,
            'completion_credited': self.completion_credited,
            'estimated_time': self.estimated_time
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Task':
        """Create task from dictionary"""
        return cls(
            id=data.get('id', str(uuid.uuid4())),
            title=data['title'],
            description=data.get('description', ''),
            priority=TaskPriority(data.get('priority', 'medium')),
            status=TaskStatus(data.get('status', 'todo')),
            category=TaskCategory(data.get('category', 'other')),
            due_date=datetime.fromisoformat(data['due_date']) if data.get('due_date') else None,
            created_at=datetime.fromisoformat(data['created_at']) if data.get('created_at') else datetime.now(),
            updated_at=datetime.fromisoformat(data['updated_at']) if data.get('updated_at') else datetime.now(),
            completed_at=datetime.fromisoformat(data['completed_at']) if data.get('completed_at') else None,
            tags=data.get('tags', []),
            subtasks=data.get('subtasks', []),
            pomodoro_count=data.get('pomodoro_count', 0),
            completion_credited=data.get('completion_credited', bool(data.get('completed_at'))),
            estimated_time=data.get('estimated_time', 0)
        )
    
    def is_overdue(self) -> bool:
        """Check if task is overdue"""
        if self.due_date and self.status != TaskStatus.COMPLETED:
            return datetime.now() > self.due_date
        return False
    
    def mark_completed(self):
        """Mark task as completed"""
        self.status = TaskStatus.COMPLETED
        self.completed_at = datetime.now()
        self.updated_at = datetime.now()
    
    def apply_status(self) -> bool:
        """Record the timestamp and return whether the first completion earns credit."""
        if self.status != TaskStatus.COMPLETED:
            self.completed_at = None
            return False
        if self.completed_at is None:
            self.mark_completed()
        if self.completion_credited:
            return False
        self.completion_credited = True
        return True

    def add_pomodoro(self):
        """Increment pomodoro count"""
        self.pomodoro_count += 1
        self.updated_at = datetime.now()
