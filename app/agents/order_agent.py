from app.agents.ms import State
from app.tools.mcp import (
    get_order_tool,
    update_order_tool,
    delete_order_tool,
    search_orders_tool
)

from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
# -----------------------------
load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

tools = [
    get_order_tool,
    update_order_tool,
    delete_order_tool,
    search_orders_tool
]

model_with_tools = model.bind_tools(tools)

tool_map = {
    "get_order_tool": get_order_tool,
    "update_order_tool": update_order_tool,
    "delete_order_tool": delete_order_tool,
    "search_orders_tool": search_orders_tool
}


import json

def tool_executor(state):

    tool_call = state["tool_call"]

    if "function" in tool_call:
        tool_name = tool_call["function"]["name"]
        args = tool_call["function"]["arguments"]
    else:
        tool_name = tool_call["name"]
        args = tool_call["args"]

    # 🔥 FIX: parse arguments properly
    if isinstance(args, str):
        args = json.loads(args)

    if tool_name not in tool_map:
        return {**state, "response": f"Unknown tool: {tool_name}", "next_agent": "end"}

    result = tool_map[tool_name].invoke(args)

    return {
        **state,
        "tool_result": result,
        "response": result,
        "next_agent": "end"
    }


def order_agent(state):

    query = state["user_query"]
    order_id = state.get("order_id")

    if not order_id:
        return {
            **state,
            "response": "Please provide your Order ID.",
            "next_agent": "order_agent",
            "waiting_for_order_id": True
        }

    enriched_query = f"""
User Query: {query}
Order ID: {order_id}

Available tools:
- get_order_tool
- update_order_tool
- delete_order_tool
- search_orders_tool
"""

    ai_response = model_with_tools.invoke(enriched_query)

    if ai_response.tool_calls:
        return {
            **state,
            "tool_call": ai_response.tool_calls[0],
            "next_agent": "tool_executor",
            "tool_result": None
        }
    if state.get("tool_result"):
        return {
            **state,
            "response": state["tool_result"],
            "next_agent": "end"
        }

    return {
        **state,
        "response": ai_response.content,
        "next_agent": "end"
    }