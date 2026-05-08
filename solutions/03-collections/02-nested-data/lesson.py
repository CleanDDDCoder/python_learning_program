def total_inventory(items):
    total = 0
    for item in items:
        total += item["quantity"]
    return total


def names_by_role(users, role):
    return [user["name"] for user in users if user["role"] == role]
