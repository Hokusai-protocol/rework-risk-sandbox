def parse_timeout(value):
    """Return a timeout in seconds, defaulting to 30."""
    if value is None:
        return 30
    return max(1, int(value))


DEFAULT_1 = 10


DEFAULT_2 = 20


DEFAULT_3 = 30


DEFAULT_4 = 40


DEFAULT_5 = 50


DEFAULT_6 = 60


DEFAULT_7 = 70
