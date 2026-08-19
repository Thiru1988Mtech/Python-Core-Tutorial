"""
Mini Project — Robust ERP API/File Processor

Simulates fetching order records from an unreliable "API" and a
sometimes-malformed file, using specific exceptions, custom exception
types, logging, and a bounded retry -- never a bare except-and-hide.
"""
import json
import logging
import random

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


class ERPProcessingError(Exception):
    """Base class for all ERP processing errors."""


class InvalidRecordError(ERPProcessingError):
    def __init__(self, record, reason):
        super().__init__(f"Invalid record {record!r}: {reason}")


class TransientAPIError(ERPProcessingError):
    """Simulated flaky network/API failure -- worth retrying."""


def fetch_orders_from_api(fail_probability: float = 0.4) -> list[dict]:
    if random.random() < fail_probability:
        raise TransientAPIError("upstream ERP API timed out")
    return [
        {"order_id": "O-1", "item": "Widget", "qty": 5, "price": 4.5},
        {"order_id": "O-2", "item": "Gadget", "qty": -2, "price": 12.0},   # bad qty
        {"order_id": "O-3", "item": "Cable", "qty": 10, "price": "n/a"},     # bad price
        {"order_id": "O-4", "item": "Sensor", "qty": 3, "price": 25.0},
    ]


def fetch_with_retry(max_attempts: int = 4) -> list[dict]:
    for attempt in range(1, max_attempts + 1):
        try:
            return fetch_orders_from_api()
        except TransientAPIError as e:
            logging.warning(f"Attempt {attempt}/{max_attempts} failed: {e}")
            if attempt == max_attempts:
                logging.error("Giving up after max retries")
                raise
    return []   # unreachable, keeps type-checkers happy


def validate_record(record: dict) -> dict:
    qty, price = record.get("qty"), record.get("price")
    if not isinstance(qty, int) or qty <= 0:
        raise InvalidRecordError(record, "qty must be a positive integer")
    if not isinstance(price, (int, float)):
        raise InvalidRecordError(record, "price must be numeric")
    return {**record, "total": round(qty * price, 2)}


def process_orders(orders: list[dict]) -> tuple[list[dict], list[str]]:
    valid, errors = [], []
    for record in orders:
        try:
            valid.append(validate_record(record))
        except InvalidRecordError as e:
            errors.append(str(e))
            logging.warning(f"Skipping bad record: {e}")
    return valid, errors


if __name__ == "__main__":
    random.seed(1)   # deterministic demo run
    try:
        orders = fetch_with_retry()
    except TransientAPIError:
        print("Could not fetch orders after retries -- aborting.")
    else:
        valid_orders, errors = process_orders(orders)
        print(json.dumps({"valid_orders": valid_orders, "errors": errors}, indent=2))
