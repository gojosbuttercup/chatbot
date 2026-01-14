export interface AgentLog {
    agent: string;
    content: string;
}

export interface PlanResponse {
    plan: string;
    logs: AgentLog[];
}