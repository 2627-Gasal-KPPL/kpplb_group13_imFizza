# Use Cases: Fizza Order CLI

![Use Case Diagram](use_case_diagram.png)

## UC01: View Menu and Prices

- **Actor:** Customer
- **Requirement:** R1
- **Main steps:**
1. Customer selects the menu option.
2. System displays the available pizzas and their prices.
3. Customer views the menu.

## UC02: Add Pizza to Cart

- **Actor:** Customer
- **Requirement:** R2
- **Main steps:**
1. Customer selects a pizza from the menu.
2. System asks for the desired quantity.
3. Customer enters the quantity.
4. System adds the selected pizza and quantity to the cart.
5. System displays a confirmation message.
- **Wrong input:**
  - Invalid menu number -> "Invalid menu selection."
  - Quantity is not a number -> "Please enter a valid quantity."
  - Quantity is zero or negative -> "Quantity must be greater than zero."

## UC03: View Cart and Total

- **Actor:** Customer
- **Requirement:** R3
- **Main steps:**
1. Customer selects the view cart option.
2. System displays the pizzas in the cart, their quantities, and subtotals.
3. System displays the total price.

## UC04: Update or Remove Cart Items

- **Actor:** Customer
- **Requirement:** R4
- **Main steps:**
1. Customer selects the update or remove option.
2. System displays the current cart items.
3. Customer selects an item.
4. Customer chooses to update its quantity or remove it.
5. System applies the requested change.
6. System displays the updated cart.
- **Wrong input:**
  - Invalid cart item number -> "Item not found."
  - Quantity is not a number -> "Please enter a valid quantity."
  - Quantity is zero or negative -> "Quantity must be greater than zero."

## UC05: Confirm Order

- **Actor:** Customer
- **Requirement:** R5, R6
- **Precondition:** Customer has at least one item in the cart.
- **Main steps:**
1. Customer selects the confirm order option.
2. System displays the final order details.
3. System asks the customer to enter their name.
4. Customer enters their name.
5. System asks for final confirmation.
6. Customer confirms the order.
7. System generates a unique Order ID.
8. System assigns the order status as `Pending`.
9. System saves the confirmed order.
10. System displays the Order ID and a success message.
- **Wrong input:**
  - Empty customer name -> "Customer name cannot be empty."
  - Empty cart -> "Your cart is empty."

## UC06: View Confirmed Orders

- **Actor:** Company Staff
- **Requirement:** R7
- **Main steps:**
1. Company Staff selects the view orders option.
2. System retrieves all saved confirmed orders.
3. System displays the Order ID, customer name, items, quantities, total price, and order status.

## UC07: Update Order Status

- **Actor:** Company Staff
- **Requirement:** R8
- **Main steps:**
1. Company Staff selects the update order status option.
2. System displays the confirmed orders.
3. Company Staff enters the Order ID.
4. System searches for the corresponding order.
5. Company Staff updates the order status to `Prepared`.
6. System saves the updated status.
7. System displays a success message.
- **Wrong input:**
  - Order ID does not exist -> "Order not found."
  - Order is already `Prepared` -> "Order is already prepared."

## UC08: View Order Preparation Status

- **Actor:** Customer
- **Requirement:** R9
- **Main steps:**
1. Customer selects the view order status option.
2. System asks the customer to enter their name.
3. Customer enters their name.
4. System searches for the confirmed order.
5. System displays the order details and its current preparation status.

- **Wrong input:**
  - Order name not found: system displays "Order not found."
