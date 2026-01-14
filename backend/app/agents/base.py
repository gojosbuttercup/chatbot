class BaseAgent:
    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role
        self.logs = []

    def reset_logs(self):
        self.logs = []

    def log(self, content: str):
        self.logs.append({
            "agent": self.name,
            "content": content
        })
