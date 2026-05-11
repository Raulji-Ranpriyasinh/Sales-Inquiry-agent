from app.tools.db import get_db_connection

# ----------------------------
# GET ORDER
# ----------------------------
def get_order(order_id: str):
    conn = get_db_connection.connect()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT * 
        FROM orders_Table
        WHERE order_id = %s
    """, (order_id,))

    result = cursor.fetchone()

    cursor.close()
    conn.close()

    return result


# ----------------------------
# SEARCH ORDERS
# ----------------------------
def search_orders(filters: dict):
    conn = get_db_connection.connect()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM orders_Table WHERE 1=1"
    params = []

    if filters.get("status"):
        query += " AND order_status = %s"
        params.append(filters["status"])

    if filters.get("vendor_name"):
        query += " AND vendor_name = %s"
        params.append(filters["vendor_name"])

    cursor.execute(query, params)
    results = cursor.fetchall()

    cursor.close()
    conn.close()

    return results


# ----------------------------
# UPDATE ORDER
# ----------------------------
def update_order(order_id: str, updates: dict):
    conn = get_db_connection.connect()
    cursor = conn.cursor()

    set_clause = ", ".join([f"{k} = %s" for k in updates.keys()])
    values = list(updates.values())

    query = f"""
        UPDATE orders_Table
        SET {set_clause}
        WHERE order_id = %s
    """

    values.append(order_id)

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()

    return {"status": "updated", "order_id": order_id}


# ----------------------------
# DELETE ORDER
# ----------------------------
def delete_order(order_id: str):
    conn = get_db_connection.connect()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM orders_Table
        WHERE order_id = %s
    """, (order_id,))

    conn.commit()

    cursor.close()
    conn.close()

    return {"status": "deleted", "order_id": order_id}


# ----------------------------
# CREATE ORDER
# ----------------------------
def create_order(order: dict):
    conn = get_db_connection.connect()
    cursor = conn.cursor()

    query = """
        INSERT INTO orders_Table (
            order_id,
            ordered_date,
            estimated_delivery_date,
            product_name,
            quantity,
            vendor_name,
            order_status,
            priority,
            message_for_vendor,
            total_amount
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        order["order_id"],
        order["ordered_date"],
        order["estimated_delivery_date"],
        order["product_name"],
        order["quantity"],
        order["vendor_name"],
        order["order_status"],
        order["priority"],
        order.get("message_for_vendor", ""),
        order["total_amount"]
    )

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()

    return {"status": "created", "order_id": order["order_id"]}