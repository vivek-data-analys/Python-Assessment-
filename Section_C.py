"""Section C - Mini Capstone: Food Delivery Order Management Console"""
import json

FILE = "orders.json"
GREEN, RESET = "\033[92m", "\033[0m"


class Order:
    def __init__(self, order_id, customer_name, items, total_amount, status="Pending"):
        self.order_id = order_id
        self.customer_name = customer_name
        self.items = items
        self.total_amount = total_amount
        self.status = status

    def to_dict(self):
        return self.__dict__.copy()

    @classmethod
    def from_dict(cls, d):
        return cls(d["order_id"], d["customer_name"], d["items"],
                   d["total_amount"], d.get("status", "Pending"))


def load_orders():
    try:
        with open(FILE) as f:
            return [Order.from_dict(d) for d in json.load(f)]
    except FileNotFoundError:
        print("(No saved orders found - starting fresh.)")
        return []
    except (json.JSONDecodeError, KeyError):
        print("Warning: orders.json is corrupted. Starting fresh.")
        return []


def save_orders(orders):
    with open(FILE, "w") as f:
        json.dump([o.to_dict() for o in orders], f, indent=4)


def next_id(orders):
    """Auto-generate ID: ORD001, ORD002, ..."""
    return f"ORD{max((int(o.order_id[3:]) for o in orders), default=0) + 1:03d}"


def place_order(orders):
    name = input("Customer name: ").strip()
    if not name:
        print("Error: customer name cannot be empty.")
        return
    items = [i.strip() for i in input("Items (comma-separated): ").split(",") if i.strip()]
    if not items:
        print("Error: at least one item is required.")
        return
    try:
        total = float(input("Total amount (Rs): "))
        if total <= 0:
            raise ValueError
    except ValueError:
        print("Error: total amount must be a positive number.")
        return
    order = Order(next_id(orders), name, items, total)
    orders.append(order)
    save_orders(orders)
    print(f"Order placed! Your order ID is {order.order_id}.")


def view_orders(orders):
    if not orders:
        print("No orders to display.")
        return
    print(f"\n{'Order ID':<10}{'Customer':<15}{'Items':>6}{'Total (Rs)':>13}  {'Status'}")
    print("-" * 60)
    for o in orders:
        line = f"{o.order_id:<10}{o.customer_name:<15}{len(o.items):>6}{o.total_amount:>13.2f}  {o.status}"
        if o.status == "Delivered":
            line = f"{GREEN}{line}  [DONE]{RESET}"
        print(line)


def search_order(orders):
    oid = input("Enter Order ID (e.g. ORD001): ").strip().upper()
    for o in orders:
        if o.order_id == oid:
            print(f"\nOrder ID : {o.order_id}\nCustomer : {o.customer_name}")
            print(f"Items    : {', '.join(o.items)}\nTotal    : Rs {o.total_amount:.2f}")
            print(f"Status   : {o.status}")
            return
    print(f"No order found with ID '{oid}'.")


def mark_delivered(orders):
    oid = input("Enter Order ID to mark Delivered: ").strip().upper()
    for o in orders:
        if o.order_id == oid:
            o.status = "Delivered"
            save_orders(orders)
            print(f"{oid} marked as Delivered.")
            return
    print(f"No order found with ID '{oid}'.")


def main():
    orders = load_orders()
    while True:
        print("\n===== FOOD DELIVERY ORDER MANAGEMENT =====")
        print("1. Place New Order\n2. View All Orders\n3. Search Order by ID")
        print("4. Exit\n5. Mark Order as Delivered (extra)")
        c = input("Choice: ").strip()
        if c == "1":
            place_order(orders)
        elif c == "2":
            view_orders(orders)
        elif c == "3":
            search_order(orders)
        elif c == "4":
            print("Goodbye!")
            break
        elif c == "5":
            mark_delivered(orders)
        else:
            print("Invalid choice. Enter 1-5.")


if __name__ == "__main__":
    main()
