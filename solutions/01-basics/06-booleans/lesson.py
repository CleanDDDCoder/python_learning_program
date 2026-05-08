def can_vote(age):
    return age >= 18


def choose_label(is_active):
    if is_active:
        return "active"
    return "inactive"
