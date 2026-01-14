from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.agents.orchestrator import AgentOrchestrator

router = APIRouter()


class PlanRequest(BaseModel):
    goal: str


class ModifyPlanRequest(BaseModel):
    original_plan: str
    instruction: str


@router.post("/")
def generate_plan(req: PlanRequest):
    try:
        orchestrator = AgentOrchestrator()
        plan, logs = orchestrator.execute(req.goal)
        return {"plan": plan, "logs": logs}
    except Exception as e:
        print("❌ PLAN ERROR:", e)
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/modify")
def modify_plan(req: ModifyPlanRequest):
    try:
        orchestrator = AgentOrchestrator()
        plan, logs = orchestrator.modify_plan(
            req.original_plan,
            req.instruction
        )
        return {"plan": plan, "logs": logs}
    except Exception as e:
        print("❌ MODIFY ERROR:", e)
        raise HTTPException(status_code=500, detail=str(e))
