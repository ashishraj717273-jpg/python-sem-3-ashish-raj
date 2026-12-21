# Name        : Ashish Raj
# Roll Number : Ru-26-02874
# Unit        : 2
# Question    : 2.1

import datetime
import math
import sys

import billing_utils as bu

INVENTORY = {
    "E101": {"name": "Wireless Mouse", "price": 799.0, "stock": 12, "category": "Electronics"},
    "E102": {"name": "LED Monitor", "price": 9500.0, "stock": 5, "category": "Electronics"},
    "E103": {"name": "Mechanical Keyboard", "price": 2499.0, "stock": 8, "category": "Electronics"},
    "S201": {"name": "Notebook Set", "price": 120.0, "stock": 40, "category": "Stationery"},
    "S202": {"name": "Gel Pen Pack", "price": 45.0, "stock": 60, "category": "Stationery"},
    "F301": {"name": "Office Chair", "price": 4500.0, "stock": 6, "category": "Furniture"},
    "G401": {"name": "Rice Bag", "price": 550.0, "stock": 20, "category": "Grocery"},
    "G402": {"name": "Cooking Oil", "price": 180.0, "stock": 25, "category": "Grocery"},
}

MENU = """
================ RETAIL STORE MENU ================
1. View inventory
2. Add item to cart
3. Update cart quantity
4. Remove item from cart
5. View cart
6. Checkout
7. Exit
===================================================
"""

def show_inventory():
    print("\nCurrent inventory:")
    print(f"{'Code':<8}{'Product':<26}{'Category':<14}{'Price':>10}{'Stock':>8}")
    print("-" * 68)
    for entry in INVENTORY.items():
        code = entry[0]
        product = entry[1]
        print(
            f"{code:<8}{product['name']:<26}{product['category']:<14}"
            f"{product['price']:>10.2f}{product['stock']:>8}"
        )
    print("-" * 68)

def read_positive_int(prompt):
    while True:
        raw = input(prompt).strip()
        if raw.isdigit() and int(raw) > 0:
            return int(raw)
        print("Please enter a positive whole number.")

def find_cart_item(cart, code):
    for item in cart:
        if item["code"] == code:
            return item
    return None

def add_to_cart(cart):
    code = input("Enter product code: ").strip().upper()
    if code not in INVENTORY:
        print("Invalid product code. Please check the inventory list.")
        return

    existing = find_cart_item(cart, code)
    already_in_cart = existing["qty"] if existing else 0
    available = INVENTORY[code]["stock"] - already_in_cart
    if available <= 0:
        print("No more units available for this product.")
        return

    quantity = read_positive_int(f"Quantity (available {available}): ")
    if quantity > available:
        print(f"Cannot add {quantity}; only {available} unit(s) available.")
        return

    if existing:
        existing["qty"] += quantity
    else:
        cart.append({"code": code, "qty": quantity})
    print(f"Added {quantity} x {INVENTORY[code]['name']} to the cart.")

def update_cart_quantity(cart):
    code = input("Enter product code to update: ").strip().upper()
    item = find_cart_item(cart, code)
    if not item:
        print("That product is not in the cart.")
        return

    available = INVENTORY[code]["stock"]
    new_quantity = read_positive_int(
        f"New quantity for {INVENTORY[code]['name']} (stock {available}): "
    )
    if new_quantity > available:
        print(f"Cannot set quantity above available stock ({available}).")
        return
    item["qty"] = new_quantity
    print("Cart quantity updated.")

def remove_from_cart(cart):
    code = input("Enter product code to remove: ").strip().upper()
    item = find_cart_item(cart, code)
    if not item:
        print("That product is not in the cart.")
        return
    cart.remove(item)
    print(f"Removed {INVENTORY[code]['name']} from the cart.")

def show_cart(cart):
    if not cart:
        print("\nYour cart is empty.")
        return

    print("\nYour cart:")
    print(f"{'Code':<8}{'Product':<26}{'Qty':>5}{'Rate':>10}{'Amount':>12}")
    print("-" * 61)
    for item in cart:
        product = INVENTORY[item["code"]]
        amount = product["price"] * item["qty"]
        print(
            f"{item['code']:<8}{product['name']:<26}{item['qty']:>5}"
            f"{product['price']:>10.2f}{amount:>12.2f}"
        )
    print("-" * 61)
    print(f"{'Subtotal':<49}{bu.calculate_subtotal(cart, INVENTORY):>12.2f}")

def process_checkout(cart, customer):
    if not cart:
        print("\nCannot checkout: the cart is empty.")
        return

    categories = {INVENTORY[item["code"]]["category"] for item in cart}
    promo_matches = categories & bu.PROMO_CATEGORIES
    subtotal = bu.calculate_subtotal(cart, INVENTORY)
    discount_info = bu.calculate_discount(subtotal, bool(promo_matches))
    discount = discount_info["discount"]
    discount_rate = discount_info["rate"]
    taxable_amount = round(subtotal - discount, 2)
    gst = bu.calculate_gst(taxable_amount)
    total = round(taxable_amount + gst, 2)
    points = math.ceil(total / 100)

    invoice = bu.build_invoice(
        customer,
        cart,
        INVENTORY,
        subtotal,
        discount_rate,
        discount,
        taxable_amount,
        gst,
        total,
        categories,
        promo_matches,
        points,
    )
    print("\n" + invoice)
    print(f"\nCheckout completed at {datetime.datetime.now():%Y-%m-%d %H:%M:%S}")

    for item in cart:
        INVENTORY[item["code"]]["stock"] -= item["qty"]
    cart.clear()

def checkout(cart):
    if not cart:
        print("\nCannot checkout: the cart is empty.")
        return
    customer = input("Customer name (press Enter for Walk-in Customer): ").strip()
    process_checkout(cart, customer or "Walk-in Customer")

def run_demo():
    print("[DEMO MODE] Using a sample cart and the built-in inventory.")
    show_inventory()
    cart = [
        {"code": "E101", "qty": 2},
        {"code": "E102", "qty": 1},
        {"code": "S201", "qty": 5},
        {"code": "G401", "qty": 3},
    ]
    show_cart(cart)
    print("\nCheckout for the demo customer:")
    process_checkout(cart, "Demo Customer")

def main():
    if "--demo" in sys.argv:
        run_demo()
        return

    cart = []
    print("Welcome to the modular retail inventory and billing system.")
    while True:
        print(MENU)
        choice = input("Choose an option (1-7): ").strip()
        if choice == "1":
            show_inventory()
        elif choice == "2":
            add_to_cart(cart)
        elif choice == "3":
            update_cart_quantity(cart)
        elif choice == "4":
            remove_from_cart(cart)
        elif choice == "5":
            show_cart(cart)
        elif choice == "6":
            checkout(cart)
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 7.")

if __name__ == "__main__":
    main()
