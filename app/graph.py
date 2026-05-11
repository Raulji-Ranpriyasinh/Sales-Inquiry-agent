# graph.py

from langgraph.graph import StateGraph, START, END

from app.agents.ms import State
from app.agents.planner_agent import planneragent
from app.agents.order_agent import order_agent, tool_executor


# -----------------------------
# CREATE GRAPH
# -----------------------------
graph = StateGraph(State)


# -----------------------------
# ADD NODES
# -----------------------------
graph.add_node("planner", planneragent)
graph.add_node("order_agent", order_agent)
graph.add_node("tool_executor", tool_executor)


# -----------------------------
# START EDGE
# -----------------------------
graph.add_edge(START, "planner")


# -----------------------------
# CONDITIONAL ROUTING
# -----------------------------
def route_next(state: State):

    next_agent = state.get("next_agent")

    if next_agent == "order_agent":
        return "order_agent"

    if next_agent == "tool_executor":
        return "tool_executor"

    return END


# planner → dynamic route
graph.add_conditional_edges(
    "planner",
    route_next
)

# order_agent → dynamic route
graph.add_conditional_edges(
    "order_agent",
    route_next
)

# tool_executor → END
graph.add_edge("tool_executor", END)


# -----------------------------
# COMPILE GRAPH
# -----------------------------
app = graph.compile()