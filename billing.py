import math

GST_PERCENT = 18
VOLUMETRIC_DIVISOR = 5000
DISCOUNT_SLABS = [(20000, 10), (5000, 5)]

def round_up_kg(weight_kg):
    kg = math.ceil(weight_kg)
    return max(kg, 1)


def chargeable_weight(actual_kg, length_cm, width_cm, height_cm):
    volumetric = length_cm * width_cm * height_cm / VOLUMETRIC_DIVISOR
    return round_up_kg(max(actual_kg, volumetric))


def parse_amount(text):
    cleaned = text.replace("Rs", "").replace(",", "").strip()
    return int(cleaned)


def discount_percent(monthly_amount):
    for minimum, percent in DISCOUNT_SLABS:
        if monthly_amount >= minimum:
            return percent
    return 0

def add_line(description, amount, lines=None):
    if lines is None:
        lines = []
    lines.append({"description": description, "amount": amount})
    return lines


def invoice_total(lines):
    subtotal = 0
    for i in range(1, len(lines)):
        subtotal += lines[i]["amount"]

    discount = subtotal * discount_percent(subtotal) // 100
    taxable = subtotal - discount
    gst = taxable * GST_PERCENT // 100

    return {
        "subtotal": subtotal,
        "discount": discount,
        "gst": gst,
        "total": taxable + gst
    }

