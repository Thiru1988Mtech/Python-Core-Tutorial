"""Module 09 — Exception Handling"""
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

# --------------------------------------------------------------- try/except/else/finally
def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Can't divide by zero")
        return None
    except TypeError as e:
        print(f"Bad types: {e}")
        return None
    else:
        print("Division succeeded")     # only runs if no exception
        return result
    finally:
        print("divide() finished")       # always runs

print(divide(10, 2))
print(divide(10, 0))
print(divide(10, "x"))

# --------------------------------------------------------------- built-in exceptions
try:
    data = {"a": 1}
    print(data["missing_key"])
except KeyError as e:
    print(f"Missing key: {e}")

try:
    values = [1, 2, 3]
    print(values[10])
except IndexError as e:
    print(f"Index error: {e}")

# --------------------------------------------------------------- raise + chaining
def parse_age(raw: str) -> int:
    if not raw.isdigit():
        raise ValueError(f"'{raw}' is not a valid age")
    return int(raw)

try:
    parse_age("abc")
except ValueError as e:
    print("Caught:", e)

def load_config():
    try:
        1 / 0
    except ZeroDivisionError as original:
        raise RuntimeError("Config load failed") from original    # preserves cause

try:
    load_config()
except RuntimeError as e:
    print("Caught:", e, "| caused by:", e.__cause__)

# --------------------------------------------------------------- custom exceptions
class InsufficientStockError(Exception):
    """Raised when an order requests more stock than is available."""
    def __init__(self, item, requested, available):
        super().__init__(f"{item}: requested {requested}, only {available} available")
        self.item, self.requested, self.available = item, requested, available


def fulfil_order(item, requested, available):
    if requested > available:
        raise InsufficientStockError(item, requested, available)
    return available - requested


try:
    fulfil_order("Widget", requested=50, available=20)
except InsufficientStockError as e:
    logging.exception("Order failed")     # logs full traceback, doesn't hide it

# --------------------------------------------------------------- exception hierarchy
try:
    int("not a number")
except (ValueError, TypeError) as e:       # catch either, in one line
    print("Numeric conversion problem:", e)

# --------------------------------------------------------------- retry concept
def unreliable_call(attempt_counter=[0]):
    attempt_counter[0] += 1
    if attempt_counter[0] < 3:
        raise ConnectionError("simulated transient failure")
    return "success"

def call_with_retry(func, max_attempts=5):
    for attempt in range(1, max_attempts + 1):
        try:
            return func()
        except ConnectionError as e:
            print(f"Attempt {attempt} failed: {e}")
            if attempt == max_attempts:
                raise      # give up after max attempts, don't hide the failure

print(call_with_retry(unreliable_call))
