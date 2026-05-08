def normalize_name(name):
    return name.strip().title()


def initials(full_name):
    first, last = full_name.split()
    return first[0].upper() + last[0].upper()
