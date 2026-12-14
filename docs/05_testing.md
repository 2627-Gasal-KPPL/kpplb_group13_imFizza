# Testing: Fizza Order CLI

## Test Cases (Run 1)

| ID | Req | File | Input | Expected | Actual | Result |
|---|---|---|---|---|---|---|
| T01 | R1 | `customer.py` | `1` -> `1` | Displays the available pizzas and their prices | Displays the available pizzas and their prices | Pass |
| T02 | R2 | `customer.py` | `1` -> `2` -> `1` -> `2` | Adds the selected pizza and quantity to the cart and displays a confirmation message | Adds the selected pizza and quantity to the cart and displays a confirmation message | Pass |
| T03 | R2 | `customer.py` | `1` -> `2` -> `99` | `"Invalid menu selection."` | `"Invalid input. Please enter a valid number."` | Fail |
| T04 | R2 | `customer.py` | `1` -> `2` -> `1` -> `abc` | `"Invalid input. Please enter a valid number."` | `"Invalid input. Please enter a valid number."` | Pass |
| T05 | R2 | `customer.py` | `1` -> `2` -> `1` -> `0` | `"Quantity must be greater than zero."` | `"Invalid input. Please enter a valid number."` | Fail |
| T06 | R3 | `customer.py` | `2` -> `1` | Displays the pizzas in the cart, their quantities, subtotals, and total price | Displays the pizzas in the cart, their quantities, subtotals, and total price | Pass |
| T07 | R4 | `customer.py` | `2` -> `2` -> `1` -> `3` | Updates item quantity and displays the updated cart | Updates item quantity and displays the updated cart | Pass |
| T08 | R4 | `customer.py` | `2` -> `3` -> `1` | Removes item from cart and displays the updated cart | Removes item from cart and displays the updated cart | Pass |
| T09 | R4 | `customer.py` | `2` -> `2` -> `99` | `"Item not found."` | `"Invalid input. Please enter a valid number."` | Fail |
| T10 | R4 | `customer.py` | `2` -> `2` -> `1` -> `abc` | `"Invalid input. Please enter a valid number."` | `"Invalid input. Please enter a valid number."` | Pass |
| T11 | R4 | `customer.py` | `2` -> `2` -> `1` -> `0` | `"Quantity must be greater than zero."` | `"Invalid input. Please enter a valid number."` | Fail |
| T12 | R5 | `customer.py` | `2` -> `4` (empty cart) | `"Your cart is empty."` | `"Your cart is empty."` | Pass |
| T13 | R5 | `customer.py` | `2` -> `4` -> `""` (empty name) | `"Name cannot be empty."` | `"Name cannot be empty."` | Pass |
| T14 | R5 | `customer.py` | `2` -> `4` -> `Budi` -> `y` | Saves the order and displays Order ID and success message | Saves the order and displays Order ID and success message | Pass |
| T15 | R6 | `staff.py` | `1` (after restarting app) | Retrieves and displays saved confirmed orders from `orders.json` | Retrieves and displays saved confirmed orders from `orders.json` | Pass |
| T16 | R7 | `staff.py` | `1` | Displays Order ID, customer name, items, quantities, total price, and order status for all confirmed orders | Displays Order ID, customer name, items, quantities, total price, and order status for all confirmed orders | Pass |
| T17 | R8 | `staff.py` | `2` -> `1` -> `FIZZ-004` | `"Order status updated to Prepared."` | `"Order status updated to Prepared."` | Pass |
| T18 | R8 | `staff.py` | `2` -> `1` -> `FIZZ-999` | `"Order not found."` | `"Order not found."` | Pass |
| T19 | R8 | `staff.py` | `2` -> `1` -> `FIZZ-004` (already `Prepared`) | `"Order is already prepared."` | `"Order status updated to Prepared."` | Fail |
| T20 | R9 | `customer.py` | `3` -> `Budi` | Displays the order details and current preparation status for Budi | Displays the order details and current preparation status for Budi | Pass |
| T21 | R9 | `customer.py` | `3` -> `Unknown` | `"No orders found for this name."` | `"No orders found for this name."` | Pass |


## Run 2 (after fixing T03, T05, T09, T11, and T19)

| ID | Actual | Result |
|---|---|---|
| T03 | `"Invalid menu selection."` | Pass |
| T05 | `"Quantity must be greater than zero."` | Pass |
| T09 | `"Item not found."` | Pass |
| T11 | `"Quantity must be greater than zero."` | Pass |
| T19 | `"Order is already prepared."` | Pass |

## Summary

21 test cases.
Run 1: 16 pass, 5 fail (T03, T05, T09, T11, T19).
Run 2: all 21 pass.