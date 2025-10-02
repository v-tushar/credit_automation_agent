from fastapi import FastAPI, Query
import uuid
from .state import CreditState
from .graph import app as graph_app

api = FastAPI(title="Credit Automation Agents API")

# Root endpoint just to check server is alive
@api.get("/")
def read_root():
    return {"message": "Welcome to the Credit Automation Agents API. Go to /docs to test."}

# Decision endpoint
@api.post("/decision")
def run_decision(user_id: str = Query(..., description="User ID to evaluate")):
    # Create initial state
    state = CreditState(trace_id=str(uuid.uuid4()), user_id=user_id)
    
    # Run the LangGraph pipeline
    result = graph_app.invoke(state)
    
    # result is already a dict (LangGraph returns dict in v0.0.45+)
    return result
