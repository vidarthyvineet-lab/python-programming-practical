# Name: VINEET VIDYARTHI
# ERP / Roll Number: 11679
# Section: 3A
# Unit: 2 - Python Collections, Modules & Functions
# Question Number: 2.1

from datetime import datetime
import math
import json
from pathlib import Path

from billing_utils import calculate_bill, format_invoice

BASE_DIR = Path(__file__).resolve().parent
INVENTORY_FILE = BASE_DIR / "inventory_sample.json"
INVOICE_FILE = BASE_DIR / "invoice.txt"


def default_inventory():
    return {
        "P101": {"name": "Notebook", "price": 60.0, "stock": 25, "category": "Stationery"},
        "P102": {"name": "Pen Pack", "price": 40.0, "stock": 30, "category": "Stationery"},
        "P201": {"name": "Water Bottle", "price": 180.0, "stock": 12, "category": "Accessories"},
        "P301": {"name": "USB Drive", "price": 550.0, "stock": 8, "category": "Electronics"},
        "P302": {"name": "Mouse", "price": 420.0, "stock": 10, "category": "Electronics"},
        "P401": {"name": "Coffee Mug", "price": 250.0, "stock": 15, "category": "Home"},
    }


def load_inventory():
    if INVENTORY_FILE.exists():
        try:
            return json.loads(INVENTORY_FILE.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            print("Inventory file could not be read; loading the default inventory.")
    inventory = default_inventory()
    INVENTORY_FILE.write_text(json.dumps(inventory, indent=4), encoding="utf-8")
    return inventory


def save_inventory(inventory):
    INVENTORY_FILE.write_text(json.dumps(inventory, indent=4), encoding="utf-8")


def show_inventory(inventory):
    print("\nPRODUCT INVENTORY")
    print(f"{'Code':<8}{'Product':<20}{'Category':<16}{'Price':>10}{'Stock':>8}")
    print("-" * 62)
    for code, item in inventory.items():
        print(f"{code:<8}{item['name']:<20}{item['category']:<16}{item['price']:>10.2f}{item['stock']:>8}")


def add_to_cart(inventory, cart):
    code = input("Enter product code: ").strip().upper()
    if code not in inventory:
        print("Product code not found.")
        return
    item = inventory[code]
    try:
        quantity = int(input("Quantity: "))
        if quantity <= 0:
            raise ValueError
    except ValueError:
        print("Quantity must be a positive whole number.")
        return
    already_in_cart = sum(entry["quantity"] for entry in cart if entry["code"] == code)
    available = item["stock"] - already_in_cart
    if quantity > available:
        print(f"Only {available} unit(s) are available for this cart.")
        return
    cart.append({
        "code": code,
        "name": item["name"],
        "category": item["category"],
        "price": float(item["price"]),
        "quantity": quantity,
        "amount": round(float(item["price"]) * quantity, 2),
    })
    print(f"Added {quantity} x {item['name']} to cart.")


def checkout(inventory, cart):
    if not cart:
        print("Cart is empty.")
        return
    customer = input("Customer name: ").strip() or "Walk-in Customer"
    subtotal = sum(item["amount"] for item in cart)
    bill = calculate_bill(subtotal)
    # Set operations track purchased categories and promotional categories.
    purchased_categories = {item["category"] for item in cart}
    promotional_categories = {"Electronics", "Stationery"}
    invoice = format_invoice(
        invoice_no=datetime.now().strftime("INV-%Y%m%d-%H%M%S"),
        customer=customer,
        cart=cart,
        bill=bill,
        categories=purchased_categories,
        promotional_categories=promotional_categories,
        timestamp=datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
    )
    INVOICE_FILE.write_text(invoice + "\n", encoding="utf-8")
    # Decrease stock only after successful invoice creation.
    for entry in cart:
        inventory[entry["code"]]["stock"] -= entry["quantity"]
    save_inventory(inventory)
    print(invoice)
    print(f"Rounded payment amount (math.ceil): Rs. {math.ceil(bill['grand_total'])}")
    print(f"Invoice saved to: {INVOICE_FILE.name}")
    cart.clear()


def main():
    inventory = load_inventory()
    cart = []  # cart items are maintained in a list
    while True:
        print("\n--- RETAIL INVENTORY & BILLING ---")
        print("1. View inventory  2. Add item  3. View cart  4. Checkout  0. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            show_inventory(inventory)
        elif choice == "2":
            add_to_cart(inventory, cart)
        elif choice == "3":
            if not cart:
                print("Cart is empty.")
            else:
                for item in cart:
                    print(f"{item['name']} x {item['quantity']} = Rs. {item['amount']:.2f}")
                print(f"Cart subtotal: Rs. {sum(item['amount'] for item in cart):.2f}")
        elif choice == "4":
            checkout(inventory, cart)
        elif choice == "0":
            print("Thank you. Exiting billing system.")
            break
        else:
            print("Invalid menu choice. Please try again.")


if __name__ == "__main__":
    main()
