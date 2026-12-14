# Design: Fizza Order CLI

## 1. Application Structure

Fizza Order CLI consists of two separate command-line applications:

- **Customer App**
- **Staff App**

## 2. Commands

### Customer App

#### Main Menu

| Command | Option | What it does |
|---|---|---|
| `1` | Browse Menu | Send user to Browse Menu |
| `2` | My Cart | Send user to My Cart |
| `3` | My Orders | Send user to My Orders |
| `0` | Exit | Exit the application |

#### Browse Menu

| Command | Option | What it does |
|---|---|---|
| `1` | View Available Pizzas | Display available pizzas and their prices |
| `2` | Add Pizza to Cart | Add selected pizzas to cart with a specified quantity |
| `0` | Back | Return to Main Menu |

#### My Cart

| Command | Option | What it does |
|---|---|---|
| `1` | View Cart | Display cart items and total price |
| `2` | Update Item Quantity | Change the quantity of a selected cart item |
| `3` | Remove Item | Remove a selected item from cart |
| `4` | Checkout | Enter customer name and confirm the order |
| `0` | Back | Return to Main Menu |

#### My Orders

| Command | Option | What it does |
|---|---|---|
| `1` | Check Order Status | Enter customer name to view order details and preparation status |
| `0` | Back | Return to Main Menu |

### Staff App

#### Main Menu

| Command | Option | What it does |
|---|---|---|
| `1` | View All Orders | Display all confirmed orders and their details |
| `2` | Manage Orders | Send staff to Manage Orders |
| `0` | Exit | Exit the application |

#### Manage Orders

| Command | Option | What it does |
|---|---|---|
| `1` | Update Order Status | Enter Order ID and update its status to Prepared |
| `0` | Back | Return to Main Menu |

## 3. Data Storage

Confirmed orders are stored in a JSON file named `orders.json`:

```json
[
  {
    "order_id": "FIZZ-001",
    "customer_name": "MiawAug",
    "items": [
      {
        "pizza_name": "Margherita",
        "unit_price": 50000,
        "quantity": 2,
        "subtotal": 100000
      }
    ],
    "total_price": 100000,
    "status": "Pending"
  }
]
```

## 4. Code Structure

| Function | Job | Req |
|---|---|---|
| `show_menu()` | Display available pizzas and their prices | R1 |
| `add_to_cart()` | Add pizzas to the cart with a specified quantity | R2 |
| `show_cart()` | Display cart items and total price | R3 |
| `cart_total()` | Calculate the total price of cart items | R3 |
| `update_cart_quantity()` | Update the quantity of a cart item | R4 |
| `remove_cart_item()` | Remove an item from the cart | R4 |
| `checkout()` | Handle customer information and order confirmation | R5 |
| `confirm_order()` | Create a new confirmed order with a unique Order ID | R5 |
| `load_orders()` | Load saved orders from `orders.json` | R6 |
| `save_orders()` | Save confirmed orders to `orders.json` | R6 |
| `view_all_orders()` | Display all confirmed orders and their details | R7 |
| `update_order_status()` | Update an order status to Prepared | R8 |
| `find_orders_by_customer_name()` | Find confirmed orders using the customer name | R9 |
| `show_customer_orders()` | Display matching orders and their preparation statuses | R9 |
