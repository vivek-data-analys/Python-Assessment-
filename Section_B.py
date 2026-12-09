"""Section B - Practical Coding Tasks (Tasks 1-4 in one file)
Run this file and choose a task from the launcher menu at the bottom.
"""
import json
import csv
import os

# ======================================================================
# Task 1: Delivery Fee Calculator
# ======================================================================
def task1_main():
    print("=" * 40)
    print("   DELIVERY FEE CALCULATOR")
    print("=" * 40)
    try:
        order_value = float(input("Enter order value (Rs): "))
        distance = float(input("Enter delivery distance (km): "))
    except ValueError:
        print("Error: please enter numeric values only.")
        return

    # Negative values -> error message and stop execution
    if order_value < 0 or distance < 0:
        print("Error: order value and distance cannot be negative.")
        return

    # Fee rules
    if order_value >= 500:
        fee = 0
    elif distance <= 5:
        fee = 30
    else:
        fee = 60

    total = order_value + fee
    print("\n" + "-" * 40)
    print(f"{'Item total':<25}: Rs {order_value:>10.2f}")
    print(f"{'Delivery fee':<25}: Rs {fee:>10.2f}" + ("  (FREE)" if fee == 0 else ""))
    print("-" * 40)
    print(f"{'Final amount payable':<25}: Rs {total:>10.2f}")
    print("-" * 40)


# ======================================================================
# Task 2: Restaurant Menu Manager
# ======================================================================
menu = {
    "Paneer Burger":  {"price": 180, "category": "Snacks"},
    "Masala Dosa":    {"price": 90,  "category": "Breakfast"},
    "Veg Biryani":    {"price": 220, "category": "Main Course"},
    "Idli Sambar":    {"price": 60,  "category": "Breakfast"},
    "Samosa":         {"price": 30,  "category": "Snacks"},
    "Dal Tadka":      {"price": 160, "category": "Main Course"},
    "Gulab Jamun":    {"price": 70,  "category": "Dessert"},
}


def view_all(menu):
    print(f"\n{'No.':<5}{'Dish':<20}{'Price (Rs)':>10}  {'Category'}")
    print("-" * 50)
    for i, (dish, info) in enumerate(menu.items(), start=1):
        print(f"{i:<5}{dish:<20}{info['price']:>10}  {info['category']}")


def filter_by_category(menu):
    cat = input("Enter category to filter: ").strip().lower()
    found = [(d, i) for d, i in menu.items() if i["category"].lower() == cat]
    if not found:
        print(f"No items found in category '{cat}'.")
        return
    print(f"\nItems in '{cat.title()}':")
    for n, (dish, info) in enumerate(found, start=1):
        print(f"{n}. {dish:<20} Rs {info['price']}")


def search_dish(menu):
    name = input("Enter dish name to search: ").strip().lower()
    for dish, info in menu.items():
        if dish.lower() == name:
            print(f"{dish} -> Rs {info['price']} ({info['category']})")
            return
    print(f"'{name}' not found in the menu.")


def task2_main():
    while True:
        print("\n===== MENU MANAGER =====")
        print("1. View all items")
        print("2. Filter by category")
        print("3. Search dish by name")
        print("0. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            view_all(menu)
        elif choice == "2":
            filter_by_category(menu)
        elif choice == "3":
            search_dish(menu)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


# ======================================================================
# Task 3: Order History File Logger
# ======================================================================
TASK3_FILE = "orders.json"


def load_orders():
    """Return list of orders; empty list on first run (no file yet)."""
    try:
        with open(TASK3_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []                      # first run
    except json.JSONDecodeError:       # subclass of ValueError (corrupt/empty file)
        print("Warning: orders.json is unreadable. Starting with an empty list.")
        return []


def add_order():
    name = input("Customer name: ").strip()
    if not name:
        print("Error: customer name cannot be empty.")
        return
    items = [i.strip() for i in input("Items (comma-separated): ").split(",") if i.strip()]
    try:
        total = float(input("Total amount (Rs): "))
    except ValueError:
        print("Error: total amount must be a number.")
        return
    if total < 0:
        print("Error: total amount cannot be negative.")
        return
    status = input("Order status (e.g. Pending/Delivered): ").strip() or "Pending"

    orders = load_orders()
    orders.append({"customer": name, "items": items, "total": total, "status": status})
    with open(TASK3_FILE, "w") as f:
        json.dump(orders, f, indent=4)
    print("Order saved successfully.")


def view_orders():
    try:
        with open(TASK3_FILE, "r") as f:
            orders = json.load(f)
    except FileNotFoundError:
        print("No orders found yet (orders.json does not exist).")
        return
    except ValueError:
        print("orders.json is corrupted.")
        return
    if not orders:
        print("No orders recorded.")
        return
    for n, o in enumerate(orders, start=1):
        print(f"\nOrder #{n}")
        print(f"  Customer : {o['customer']}")
        print(f"  Items    : {', '.join(o['items'])}")
        print(f"  Total    : Rs {o['total']:.2f}")
        print(f"  Status   : {o['status']}")


def task3_main():
    while True:
        print("\n===== ORDER HISTORY LOGGER =====")
        print("1. Add Order\n2. View Orders\n0. Exit")
        c = input("Choice: ").strip()
        if c == "1":
            add_order()
        elif c == "2":
            view_orders()
        elif c == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


# ======================================================================
# Task 4: Delivery Rider OOP System
# ======================================================================
TASK4_FILE = "riders.csv"


class Rider:
    def __init__(self, rider_id, name, status="Available", total_deliveries=0):
        self.rider_id = rider_id
        self.name = name
        self.status = status
        self.total_deliveries = total_deliveries

    def assign_order(self, order_id):
        if self.status == "On Delivery":
            print(f"{self.name} is already on a delivery.")
            return
        self.status = "On Delivery"
        print(f"Order {order_id} assigned to {self.name}.")

    def complete_delivery(self):
        if self.status != "On Delivery":
            print(f"{self.name} has no active delivery.")
            return
        self.total_deliveries += 1
        self.status = "Available"
        print(f"{self.name} completed a delivery. Total: {self.total_deliveries}")

    def display_info(self):
        print(f"ID: {self.rider_id} | Name: {self.name} | "
              f"Status: {self.status} | Deliveries: {self.total_deliveries}")


def load_riders():
    riders = []
    if os.path.exists(TASK4_FILE):
        with open(TASK4_FILE, newline="") as f:
            for row in csv.DictReader(f):
                riders.append(Rider(int(row["rider_id"]), row["name"],
                                    row["status"], int(row["total_deliveries"])))
    return riders


def save_riders(riders):
    with open(TASK4_FILE, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rider_id", "name", "status", "total_deliveries"])
        for r in riders:
            w.writerow([r.rider_id, r.name, r.status, r.total_deliveries])


def find_rider(riders):
    try:
        rid = int(input("Enter rider ID: "))
    except ValueError:
        print("Rider ID must be a number.")
        return None
    for r in riders:
        if r.rider_id == rid:
            return r
    print("Rider not found.")
    return None


def task4_main():
    riders = load_riders()
    if not riders:
        riders = [Rider(1, "Ravi"), Rider(2, "Amit"), Rider(3, "Neha")]

    while True:
        print("\n===== RIDER SYSTEM =====")
        print("1. Show all riders\n2. Assign order\n3. Complete delivery\n0. Save & Exit")
        c = input("Choice: ").strip()
        if c == "1":
            for r in riders:
                r.display_info()
        elif c == "2":
            r = find_rider(riders)
            if r:
                r.assign_order(input("Enter order ID: ").strip())
        elif c == "3":
            r = find_rider(riders)
            if r:
                r.complete_delivery()
        elif c == "0":
            save_riders(riders)
            print("Rider data saved to riders.csv. Goodbye!")
            break
        else:
            print("Invalid choice.")


# ======================================================================
# Launcher
# ======================================================================
def main():
    tasks = {"1": task1_main, "2": task2_main, "3": task3_main, "4": task4_main}
    while True:
        print("\n########## SECTION B - PRACTICAL TASKS ##########")
        print("1. Task 1 - Delivery Fee Calculator")
        print("2. Task 2 - Restaurant Menu Manager")
        print("3. Task 3 - Order History File Logger")
        print("4. Task 4 - Delivery Rider OOP System")
        print("0. Exit")
        c = input("Select task: ").strip()
        if c == "0":
            print("Goodbye!")
            break
        elif c in tasks:
            tasks[c]()
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
