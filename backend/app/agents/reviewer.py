from app.agents.base import BaseAgent
from app.llm.client import call_llm


class ReviewerAgent(BaseAgent):
    def __init__(self):
        super().__init__("Reviewer", "Plan Validation")

    def run(self, plan: str) -> str:
        self.reset_logs()

        prompt = f"""
You are a strict Reviewer agent.

CHECK THE PLAN FOR:
1. Timetable structure
2. Clear time slots
3. Respect of constraints
4. Measurable goals
5. Mention of resources

DECISION:
- If anything is missing:
  REJECTED: <list issues>
- Otherwise:
  APPROVED

PLAN:
{plan}
"""

        self.log("Reviewing plan")
        feedback = call_llm(prompt)
        self.log(feedback)

        return feedback
