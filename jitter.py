def jitter(delay, factor):
    return delay * (1 + factor)


def no_jitter(delay):
    return delay


def half_jitter(delay):
    return delay / 2


def double_jitter(delay):
    return delay * 2
