from order_manager import (
    add_to_cart,
    cart_total,
    confirm_order,
    find_orders_by_customer_name,
    remove_cart_item,
    update_cart_quantity,
)


MENU = [
    {"name": "Margherita", "price": 50000},
    {"name": "Pepperoni", "price": 65000},
    {"name": "Hawaiian", "price": 60000},
    {"name": "Cheese Lovers", "price": 70000},
]


def read_integer(
    prompt,
    minimum=None,
    maximum=None,
    range_error="Invalid input. Please enter a valid number.",
):
    """Read an integer, optionally enforcing an inclusive range."""
    while True:
        try:
            number = int(input(prompt).strip())
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        if (minimum is not None and number < minimum) or (
            maximum is not None and number > maximum
        ):
            print(range_error)
            continue

        return number


def show_menu():
    """Display the available pizzas and their prices."""
    print("\n--- Available Pizzas ---")
    for index, pizza in enumerate(MENU, start=1):
        print(f"{index}. {pizza['name']} - Rp{pizza['price']:,}")


def show_cart(cart):
    """Display cart contents and its total price."""
    if not cart:
        print("\nYour cart is empty.")
        return

    print("\n--- My Cart ---")
    for index, item in enumerate(cart, start=1):
        subtotal = item["unit_price"] * item["quantity"]
        print(
            f"{index}. {item['pizza_name']} x{item['quantity']} "
            f"- Rp{subtotal:,}"
        )
    print(f"Total: Rp{cart_total(cart):,}")


def handle_add_pizza(cart):
    """Handle pizza selection and quantity input."""
    show_menu()
    pizza_choice = read_integer(
        "Select pizza number: ",
        minimum=1,
        maximum=len(MENU),
        range_error="Invalid menu selection.",
    )
    pizza = MENU[pizza_choice - 1]

    quantity = read_integer(
        "Enter quantity: ",
        minimum=1,
        range_error="Quantity must be greater than zero.",
    )

    add_to_cart(cart, pizza, quantity)
    print(f"{pizza['name']} added to cart.")


def browse_menu(cart):
    """Display Browse Menu options and handle menu navigation."""
    while True:
        print("\n--- Browse Menu ---")
        print("1. View Available Pizzas")
        print("2. Add Pizza to Cart")
        print("0. Back")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            show_menu()
        elif choice == "2":
            handle_add_pizza(cart)
        elif choice == "0":
            break
        else:
            print("Invalid option. Please try again.")


def checkout(cart):
    """Collect customer details and ask for order confirmation."""
    if not cart:
        print("Your cart is empty.")
        return

    show_cart(cart)
    customer_name = input("\nEnter your name: ").strip()
    if not customer_name:
        print("Name cannot be empty.")
        return

    print("\nPlease review your order:")
    print(f"Customer: {customer_name}")
    show_cart(cart)

    confirmation = input("\nConfirm this order? (y/n): ").strip().casefold()
    if confirmation != "y":
        print("Order was not submitted.")
        return

    order = confirm_order(customer_name, cart)
    if order is None:
        print("Could not save your order. Please try again.")
        return

    print(f"Order confirmed! Your Order ID is {order['order_id']}.")
    cart.clear()


def manage_cart(cart):
    """Display cart management options and route the selected action."""
    while True:
        print("\n--- My Cart ---")
        print("1. View Cart")
        print("2. Update Item Quantity")
        print("3. Remove Item")
        print("4. Checkout")
        print("0. Back")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            show_cart(cart)
        elif choice == "2":
            if not cart:
                print("Your cart is empty.")
                continue

            show_cart(cart)
            number = read_integer(
                "Enter item number: ",
                minimum=1,
                maximum=len(cart),
                range_error="Item not found.",
            )
            quantity = read_integer(
                "Enter new quantity: ",
                minimum=1,
                range_error="Quantity must be greater than zero.",
            )
            update_cart_quantity(cart, number, quantity)
            print("Cart quantity updated.")
        elif choice == "3":
            if not cart:
                print("Your cart is empty.")
                continue

            show_cart(cart)
            number = read_integer(
                "Enter item number: ",
                minimum=1,
                maximum=len(cart),
                range_error="Item not found.",
            )
            remove_cart_item(cart, number)
            print("Item removed from cart.")
        elif choice == "4":
            checkout(cart)
        elif choice == "0":
            break
        else:
            print("Invalid option. Please try again.")


def show_customer_orders():
    """Find and display orders associated with the entered customer name."""
    customer_name = input("Enter your name: ").strip()
    if not customer_name:
        print("Name cannot be empty.")
        return

    orders = find_orders_by_customer_name(customer_name)
    if not orders:
        print("No orders found for this name.")
        return

    print("\n--- Your Orders ---")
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


def main():
    """Run the Customer App main menu."""
    cart = []

    while True:
        print("\n=== Fizza Order - Customer App ===")
        print("1. Browse Menu")
        print("2. My Cart")
        print("3. My Orders")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            browse_menu(cart)
        elif choice == "2":
            manage_cart(cart)
        elif choice == "3":
            show_customer_orders()
        elif choice == "0":
            print("Thank you for using Fizza Order!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()