# Name        : Ashish Raj
# Roll Number : Ru-26-02874
# Unit        : 2
# Question    : 2.1

from datetime import datetime
from math import ceil

GST_RATE = 0.18
PROMO_CATEGORIES = {"Electronics", "Stationery"}

def calculate_subtotal(cart, inventory):
    subtotal = 0.0
    for item in cart:
        product = inventory[item["code"]]
        subtotal += product["price"] * item["qty"]
    return round(subtotal, 2)

def tiered_discount_rate(subtotal):
    if subtotal >= 5000:
        return 0.10
    if subtotal >= 2000:
        return 0.05
    return 0.0

def calculate_discount(subtotal, promo_applied=False):
    rate = tiered_discount_rate(subtotal)
    if promo_applied:
        rate += 0.05
    return {"discount": round(subtotal * rate, 2), "rate": rate}

def calculate_gst(taxable_amount, rate=GST_RATE):
    return round(taxable_amount * rate, 2)

def loyalty_points(total):
    return ceil(total / 100)

def timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def build_invoice(
    customer,
    cart,
    inventory,
    subtotal,
    discount_rate,
    discount,
    taxable_amount,
    gst,
    total,
    categories,
    promo_matches,
    points,
):
    lines = [
        "=" * 64,
        "RETAIL INVENTORY & BILLING SYSTEM".center(64),
        "=" * 64,
        f"Invoice timestamp : {timestamp()}",
        f"Customer          : {customer}",
        "-" * 64,
        f"{'Item':<26}{'Qty':>5}{'Rate':>10}{'Amount':>12}",
        "-" * 64,
    ]

    for item in cart:
        product = inventory[item["code"]]
        amount = product["price"] * item["qty"]
        lines.append(
            f"{product['name']:<26}{item['qty']:>5}"
            f"{product['price']:>10.2f}{amount:>12.2f}"
        )

    lines.extend(
        [
            "-" * 64,
            f"{'Subtotal':<53}{subtotal:>11.2f}",
            f"{'Discount':<44}{discount_rate * 100:>8.0f}%{discount:>11.2f}",
            f"{'Taxable amount':<53}{taxable_amount:>11.2f}",
            f"{'GST (18%)':<53}{gst:>11.2f}",
            f"{'GRAND TOTAL':<53}{total:>11.2f}",
            "-" * 64,
            f"Unique categories : {', '.join(sorted(categories))}",
            f"Promo categories  : {', '.join(sorted(promo_matches)) or 'None'}",
            f"Loyalty points    : {points}",
            "=" * 64,
            "Thank you for shopping with us!",
        ]
    )
    return "\n".join(lines)
