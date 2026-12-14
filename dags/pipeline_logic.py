from math import isfinite

def validate(rows):
    issues = []
    seen = set()
    for i, row in enumerate(rows):
        order_id = (row.get("order_id") or "").strip()
        if not order_id:
            issues.append(f"row {i}: missing order ID")
        elif order_id in seen:
            issues.append(f"row {i}: duplicate order ID")
        seen.add(order_id)
        try:
            price = float(row["price"])
            if not isfinite(price) or price < 0:
                issues.append(f"row {i}: invalid price")
        except (ValueError, TypeError, KeyError):
            issues.append(f"row {i}: invalid price")
    if not rows:
        issues.append("empty dataset")
    return issues
