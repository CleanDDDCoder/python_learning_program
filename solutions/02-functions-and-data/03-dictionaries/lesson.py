def get_email(user):
    return user["email"]


def count_roles(users):
    counts = {}
    for user in users:
        role = user["role"]
        counts[role] = counts.get(role, 0) + 1
    return counts
