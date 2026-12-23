"""Task 4: FastAPI interface scaffold; wiring intentionally deferred."""
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="GridCare Agent Service (practice)")

class AgentRequest(BaseModel):
    session_id: str
    query: str

@app.get("/health")
def health():
    return {"status": "SCAFFOLD_ONLY", "service": "gridcare-agent-service", "agents": ["Supervisor", "Diagnostic", "Inventory", "Dispatch"]}

@app.post("/agent/chat")
def chat(request: AgentRequest):
    raise NotImplementedError("Task 4: wire DiagnosticAgent")

@app.post("/agent/query")
def query(request: AgentRequest):
    raise NotImplementedError("Task 4: wire GridCareSupervisorAgent")
