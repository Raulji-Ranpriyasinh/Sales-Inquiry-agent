from typing import TypedDict, List, Optional, Dict, Any
class State(TypedDict):
    '''
    Shared Defined State for the Agents
    '''
    user_query: str
    chat_history: str
    plan: List[str]
    next_agent: Optional[str]
    
    order_id: Optional[str]
    waiting_for_order_id: bool
    order_context: Optional[dict]   # current selected order
    pending_action: Optional[str]   # what user wants to do
    tool_result: Optional[dict]     # DB response
    needs_clarification: bool  
    tool_call: Optional[Dict[str, Any]]   # ✅ ADD THIS (IMPORTANT)
