from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from app.graph import app as graph_app
from dotenv import load_dotenv
# -----------------------------
load_dotenv()
# FASTAPI INIT
# -----------------------------
api = FastAPI()


# -----------------------------
# REQUEST MODEL
# -----------------------------
class QueryRequest(BaseModel):
    query: str


# -----------------------------
# AI ENDPOINT
# -----------------------------
@api.post("/chat")
async def chat(req: QueryRequest):

    # Initial LangGraph state
    initial_state = {
        "user_query": req.query,
        "chat_history": "",

        "plan": [],
        "next_agent": None,

        "order_id": req.order_id,
        "waiting_for_order_id": False,

        "order_context": None,
        "pending_action": None,

        "tool_call": None,
        "tool_result": None,

        "needs_clarification": False
    }

    # Run graph
    result = graph_app.invoke(initial_state)

    return {
        "response": result.get("response"),
        "tool_result": result.get("tool_result"),
        "state": result
    }