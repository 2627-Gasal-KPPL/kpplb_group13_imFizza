import json
from pathlib import Path


ORDERS_FILE = Path(__file__).with_name("orders.json")


def load_orders():
    """Load confirmed orders from the JSON file."""
    if not ORDERS_FILE.exists():
        return []

    try:
        with ORDERS_FILE.open("r", encoding="utf-8") as file:
            orders = json.load(file)

        if not isinstance(orders, list):
            raise ValueError("The JSON data must be a list.")

        return orders
    except (json.JSONDecodeError, OSError, ValueError) as error:
        print(f"Could not read orders.json: {error}")
        print("Starting with an empty order list.")
        return []


def save_orders(orders):
    """Save confirmed orders to the JSON file."""
    try:
        with ORDERS_FILE.open("w", encoding="utf-8") as file:
            json.dump(orders, file, indent=2, ensure_ascii=False)
        return True
    except OSError as error:
        print(f"Could not save orders: {error}")
        return False
