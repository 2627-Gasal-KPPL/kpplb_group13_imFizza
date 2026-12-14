# Fizza Order CLI
A terminal-based pizza ordering and order management application for customers and restaurant staff.

## Members
- Muhammad Faza Ismail (NRP: 5025251239)
- Muhammad Faqih (NRP: 5025251076)

## How to Run
Needs Python 3.10 or newer (no external libraries required).

Run the **Customer App** to browse the menu, manage your cart, place orders, and check order status:
```
python src/customer.py
```

Run the **Staff App** (in a separate terminal) to view confirmed orders and update their preparation status:
```
python src/staff.py
```

## Example

### Customer App (`customer.py`)
```
=== Fizza Order - Customer App ===
1. Browse Menu
2. My Cart
3. My Orders
0. Exit
Choose an option: 1

--- Browse Menu ---
1. View Available Pizzas
2. Add Pizza to Cart
0. Back
Choose an option: 2

--- Available Pizzas ---
1. Margherita - Rp50,000
2. Pepperoni - Rp65,000
3. Hawaiian - Rp60,000
4. Cheese Lovers - Rp70,000
Select pizza number: 1
Enter quantity: 2
Margherita added to cart.

--- Browse Menu ---
1. View Available Pizzas
2. Add Pizza to Cart
0. Back
Choose an option: 0

=== Fizza Order - Customer App ===
1. Browse Menu
2. My Cart
3. My Orders
0. Exit
Choose an option: 2

--- My Cart ---
1. View Cart
2. Update Item Quantity
3. Remove Item
4. Checkout
0. Back
Choose an option: 4

--- My Cart ---
1. Margherita x2 - Rp100,000
Total: Rp100,000

Enter your name: Budi

Please review your order:
Customer: Budi

--- My Cart ---
1. Margherita x2 - Rp100,000
Total: Rp100,000

Confirm this order? (y/n): y
Order confirmed! Your Order ID is FIZZ-001.
```

### Staff App (`staff.py`)
```
=== Fizza Order - Staff App ===
1. View All Orders
2. Manage Orders
0. Exit
Choose an option: 1

--- All Confirmed Orders ---

Order ID: FIZZ-001
Customer: Budi
- Margherita x2 (Rp100,000)
Total: Rp100,000
Status: Pending

=== Fizza Order - Staff App ===
1. View All Orders
2. Manage Orders
0. Exit
Choose an option: 2

--- Manage Orders ---
1. Update Order Status
0. Back
Choose an option: 1
Enter Order ID: FIZZ-001
Order status updated to Prepared.
```