from pydantic import BaseModel

class PlanRequest(BaseModel):
    goal: str

class PlanModifyRequest(BaseModel):
    original_plan: str
    instruction: str
