def clamp(value, low, high):
    return max(low, min(value, high))


def is_clamped(value, low, high):
    return clamp(value, low, high) == value


def clamp_unit(value):
    return clamp(value, 0, 1)


def clamp_percent(value):
    return clamp(value, 0, 100)


def clamp_byte(value):
    return clamp(value, 0, 255)
