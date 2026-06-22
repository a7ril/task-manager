from datetime import datetime


class Task:
    def __init__(self, title, priority="medium", done=False, created_at=None):
        self.title = title
        self.priority = priority
        self.done = done
        self.created_at = created_at or datetime.now().strftime("%Y-%m-%d %H:%M")

    def to_dict(self):
        return {
            'title': self.title,
            'priority': self.priority,
            'done': self.done,
            'created_at': self.created_at
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data['title'], data['priority'], data['done'], data['created_at'])
