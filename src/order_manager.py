from storage import load_orders, save_orders


def add_to_cart(cart, pizza, quantity):
    """Add a pizza to the cart or increase its existing quantity."""
    for item in cart:
        if item["pizza_name"] == pizza["name"]:
            item["quantity"] += quantity
            return

    cart.append({
        "pizza_name": pizza["name"],
        "unit_price": pizza["price"],
        "quantity": quantity,
    })


def cart_total(cart):
    """Calculate the total price of all items in the cart."""
    return sum(
        item["unit_price"] * item["quantity"]
        for item in cart
    )


def update_cart_quantity(cart, item_number, quantity):
    """Update the quantity of a cart item using its displayed number."""
    if 1 <= item_number <= len(cart):
        cart[item_number - 1]["quantity"] = quantity
        return True
    return False


def remove_cart_item(cart, item_number):
    """Remove a cart item using its displayed number."""
    if 1 <= item_number <= len(cart):
        cart.pop(item_number - 1)
        return True
    return False


def generate_order_id(orders):
    """Generate the next sequential FIZZ order ID."""
    highest_number = 0

    for order in orders:
        order_id = order.get("order_id", "")
        if order_id.startswith("FIZZ-"):
            try:
                highest_number = max(highest_number, int(order_id[5:]))
            except ValueError:
                continue

    return f"FIZZ-{highest_number + 1:03d}"


def confirm_order(customer_name, cart):
    """Create a confirmed order and persist it to the JSON file."""
    if not cart:
        return None

    orders = load_orders()
    order = {
        "order_id": generate_order_id(orders),
        "customer_name": customer_name,
        "items": [
            {
                "pizza_name": item["pizza_name"],
                "unit_price": item["unit_price"],
                "quantity": item["quantity"],
                "subtotal": item["unit_price"] * item["quantity"],
            }
            for item in cart
        ],
        "total_price": cart_total(cart),
        "status": "Pending",
    }

    orders.append(order)
    if save_orders(orders):
        return order
    return None


def find_orders_by_customer_name(customer_name):
    """Return orders whose customer name matches the supplied name."""
    orders = load_orders()
    normalized_name = customer_name.strip().casefold()

    return [
        order for order in orders
        if order.get("customer_name", "").strip().casefold()
        == normalized_name
    ]


def update_order_status(order_id, new_status):
    """Update and save the status of an order identified by Order ID."""
    orders = load_orders()
    normalized_id = order_id.strip().casefold()

    for order in orders:
        if order.get("order_id", "").casefold() == normalized_id:
            if order.get("status") == new_status:
                return "already_prepared"

            order["status"] = new_status
            if save_orders(orders):
                return "updated"
            return "error"

    return "not_found"