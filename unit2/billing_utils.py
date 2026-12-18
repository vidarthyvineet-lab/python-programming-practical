# Name: VINEET VIDYARTHI
# ERP / Roll Number: 11679
# Section: 3A
# Unit: 2 - Python Collections, Modules & Functions
# Question Number: 2.1 (helper module)

"""Reusable billing calculations for the retail inventory practical."""


def get_discount_rate(subtotal):
    """Return tiered discount rate based on the cart subtotal."""
    if subtotal >= 3000:
        return 0.10
    if subtotal >= 1000:
        return 0.05
    return 0.0


def calculate_bill(subtotal, gst_rate=0.05):
    discount_rate = get_discount_rate(subtotal)
    discount = subtotal * discount_rate
    taxable_amount = subtotal - discount
    gst = taxable_amount * gst_rate
    grand_total = taxable_amount + gst
    return {
        "subtotal": round(subtotal, 2),
        "discount_rate": discount_rate,
        "discount": round(discount, 2),
        "taxable_amount": round(taxable_amount, 2),
        "gst_rate": gst_rate,
        "gst": round(gst, 2),
        "grand_total": round(grand_total, 2),
    }


def format_invoice(invoice_no, customer, cart, bill, categories, promotional_categories, timestamp):
    lines = [
        "=" * 58,
        "                 VINEET'S RETAIL STORE",
        "=" * 58,
        f"Invoice No : {invoice_no}",
        f"Customer   : {customer}",
        f"Date/Time  : {timestamp}",
        "-" * 58,
        f"{'Item':<22}{'Qty':>5}{'Price':>10}{'Amount':>13}",
        "-" * 58,
    ]
    for item in cart:
        lines.append(f"{item['name'][:21]:<22}{item['quantity']:>5}{item['price']:>10.2f}{item['amount']:>13.2f}")
    lines.extend([
        "-" * 58,
        f"Subtotal:                         Rs. {bill['subtotal']:>9.2f}",
        f"Discount ({bill['discount_rate'] * 100:.0f}%):                  -Rs. {bill['discount']:>8.2f}",
        f"GST ({bill['gst_rate'] * 100:.0f}%):                        Rs. {bill['gst']:>9.2f}",
        f"GRAND TOTAL:                      Rs. {bill['grand_total']:>9.2f}",
        "-" * 58,
        "Purchased categories: " + (", ".join(sorted(categories)) if categories else "None"),
        "Promotional categories matched: " + (", ".join(sorted(categories & promotional_categories)) or "None"),
        "Thank you for shopping!",
        "=" * 58,
    ])
    return "\n".join(lines)
