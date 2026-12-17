def clamp(value, low, high):
    return max(low, min(value, high))


def is_clamped(value, low, high):
    return clamp(value, low, high) == value
