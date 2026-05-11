#planner_agent.py

from typing import TypedDict
from pydantic import BaseModel
from typing import TypedDict, List, Optional
from app.prompts import systemprompts
from langchain_google_genai import ChatGoogleGenerativeAI
from app.agents.ms import State
from dotenv import load_dotenv
# -----------------------------
load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

class Plan(BaseModel):
    steps: List[str]
    route: List[str]



structureAns=model.with_structured_output(Plan)


def planneragent(state: State):
    '''
    Identify the user query and decide the next step
    '''
    query=state["user_query"]

    chain = systemprompts.planner_Prompt | structureAns
    result= chain.invoke({"query":query})
    state["plan"]=result.steps
    state["next_agent"]=result.route[0] if result.route else "support_agent"

    return state

