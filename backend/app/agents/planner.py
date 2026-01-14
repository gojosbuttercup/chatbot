from app.agents.base import BaseAgent
from app.llm.client import call_llm


class PlannerAgent(BaseAgent):
    def __init__(self):
        super().__init__("Planner", "Structured Planning")

    def run(self, research_output: str) -> str:
        self.reset_logs()

        prompt = f"""
You are a Planner agent.

INPUT INFORMATION:
{research_output}

MANDATORY RULES:
1. Do NOT assume any domain.
2. Use ONLY the given information.
3. Respect all constraints.
4. Output MUST be a timetable.
5. Each slot MUST include:
   - Task/Subject
   - Topic/Focus
   - Measurable Goal
   - Resource/Textbook
6. NO generic advice. NO paragraphs.

FORMAT STRICTLY AS:

Week X:
  Day – Time:
    Task/Subject:
    Topic/Focus:
    Goal:
    Resource/Textbook:
"""

        self.log("Constructing timetable")
        plan = call_llm(prompt)
        self.log(plan)

        return plan

    def modify(self, original_plan: str, instruction: str) -> str:
        self.reset_logs()

        prompt = f"""
You are a Planner agent.

ORIGINAL PLAN:
{original_plan}

USER MODIFICATION REQUEST:
{instruction}

RULES:
- Apply ONLY requested changes
- Preserve structure
- Do NOT rewrite entire plan
"""

        self.log("Applying user modification")
        revised = call_llm(prompt)
        self.log(revised)

        return revised
