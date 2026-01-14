from app.agents.base import BaseAgent
from app.rag.retriever import retrieve_context
from app.llm.client import call_llm


class ResearcherAgent(BaseAgent):
    def __init__(self):
        super().__init__("Researcher", "Information Gathering")

    def run(self, goal: str) -> str:
        self.reset_logs()

        if not goal or not goal.strip():
            raise ValueError("ResearcherAgent received empty goal")

        context = retrieve_context(goal) or "No additional context found."

        prompt = f"""
You are a Researcher agent in a multi-agent planning system.

USER GOAL:
{goal}

RETRIEVED CONTEXT:
{context}

TASKS:
- Extract constraints (time, days, limits)
- Identify required subjects/topics
- Recommend standard textbooks/resources
- Do NOT plan or schedule yet

Respond using bullet points only.
"""

        self.log("Analyzing goal and retrieving constraints")
        response = call_llm(prompt)
        self.log(response)

        return response
