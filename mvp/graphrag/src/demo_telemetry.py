"""R18 compatibility adapter: intentionally no telemetry exporter or network.
Retains archived workflow decorators; elapsed time measured by runner.
"""
from functools import wraps

def instrument(_operation):
    def decorate(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            return fn(*args, **kwargs)
        return wrapper
    return decorate

from contextlib import contextmanager

@contextmanager
def measure(_operation):
    yield

def observe_http(_status):
    pass
