"""Call a function again when it fails."""

import time


def retry(func, attempts=3, delay=1.0, max_delay=30.0):
    """Return func()'s result, trying up to `attempts` times.

    The wait doubles after each failure, up to `max_delay` seconds.
    """
    for attempt in range(attempts):
        try:
            return func()
        except Exception:
            if attempt == attempts - 1:
                raise
            time.sleep(min(delay * 2**attempt, max_delay))
