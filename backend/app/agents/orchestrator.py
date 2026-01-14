from app.agents.researcher import ResearcherAgent
from app.agents.planner import PlannerAgent
from app.agents.reviewer import ReviewerAgent


class AgentOrchestrator:
    def __init__(self):
        self.researcher = ResearcherAgent()
        self.planner = PlannerAgent()
        self.reviewer = ReviewerAgent()

    def execute(self, goal: str):
        logs = []

        research = self.researcher.run(goal)
        logs.extend(self.researcher.logs)

        plan = self.planner.run(research)
        logs.extend(self.planner.logs)

        review = self.reviewer.run(plan)
        logs.extend(self.reviewer.logs)

        if review.startswith("REJECTED"):
            plan = self.planner.run(
                research + "\n\nReviewer feedback:\n" + review
            )
            logs.extend(self.planner.logs)

        return plan, logs

    def modify_plan(self, original_plan: str, instruction: str):
        logs = []

        revised = self.planner.modify(original_plan, instruction)
        logs.extend(self.planner.logs)

        review = self.reviewer.run(revised)
        logs.extend(self.reviewer.logs)

        return revised, logs
