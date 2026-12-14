from order_manager import update_order_status
from storage import load_orders


def view_all_orders():
    """Display all confirmed orders and their details."""
    orders = load_orders()
    if not orders:
        print("\nThere are no confirmed orders.")
        return

    print("\n--- All Confirmed Orders ---")
    for order in orders:
        print(f"\nOrder ID: {order['order_id']}")
        print(f"Customer: {order['customer_name']}")
        for item in order["items"]:
            print(
                f"- {item['pizza_name']} x{item['quantity']} "
                f"(Rp{item['subtotal']:,})"
            )
        print(f"Total: Rp{order['total_price']:,}")
        print(f"Status: {order['status']}")


def manage_orders():
    """Display order-management options and handle status updates."""
    while True:
        print("\n--- Manage Orders ---")
        print("1. Update Order Status")
        print("0. Back")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            order_id = input("Enter Order ID: ").strip()
            if not order_id:
                print("Order ID cannot be empty.")
                continue

            result = update_order_status(order_id, "Prepared")
            if result == "updated":
                print("Order status updated to Prepared.")
            elif result == "not_found":
                print("Order not found.")
            elif result == "already_prepared":
                print("Order is already prepared.")
            else:
                print("Could not save the updated order.")
        elif choice == "0":
            break
        else:
            print("Invalid option. Please try again.")


def main():
    """Run the Staff App main menu."""
    while True:
        print("\n=== Fizza Order - Staff App ===")
        print("1. View All Orders")
        print("2. Manage Orders")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            view_all_orders()
        elif choice == "2":
            manage_orders()
        elif choice == "0":
            print("Staff App closed.")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
