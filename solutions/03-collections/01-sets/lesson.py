def unique_sorted(values):
    return sorted(set(values))


def overlap(left, right):
    return sorted(set(left) & set(right))
