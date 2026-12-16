"""Call a function again when it fails."""

import time


def retry(func, attempts=3, delay=1.0):
    """Return func()'s result, trying up to `attempts` times."""
    for attempt in range(attempts):
        try:
            return func()
        except Exception:
            if attempt == attempts - 1:
                raise
            time.sleep(delay)
