from app.tools.order_tools import get_order,update_order,search_orders,delete_order
from langchain_core.tools import tool

@tool
def get_order_tool(order_id: str):
    """Fetch order by ID"""
    return get_order(order_id)


@tool
def update_order_tool(order_id: str, updates: dict):
    """Update order fields"""
    return update_order(order_id, updates)


@tool
def delete_order_tool(order_id: str):
    """Delete order"""
    return delete_order(order_id)

@tool
def search_orders_tool(status: str = None, vendor_name: str = None):
    """Search orders with filters"""
    return search_orders({
        "status": status,
        "vendor_name": vendor_name
    })