"""
Mini Project — Production-style Python Service

    API
     |
    Service Layer
     |
    Data Processing
     |
    Database
     |
    Logging
     |
    Error Handling

A layered, in-memory order-processing service. Each layer only talks to
the one below it -- the same separation of concerns you'd use in a real
FastAPI/Flask backend. This is the bridge to Module 14: Python Project
Structure & Engineering.
"""
import logging
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger("erp_service")


# --------------------------------------------------------------- errors
class ServiceError(Exception):
    """Base class for all service-layer errors."""


class OrderValidationError(ServiceError):
    pass


class InsufficientStockError(ServiceError):
    pass


# --------------------------------------------------------------- domain model
class OrderStatus(str, Enum):
    CREATED = "created"
    FULFILLED = "fulfilled"
    REJECTED = "rejected"


@dataclass
class Order:
    order_id: str
    item: str
    qty: int
    status: OrderStatus = OrderStatus.CREATED


# --------------------------------------------------------------- database layer
class InMemoryDatabase:
    """Stand-in for a real DB (e.g. Postgres via SQLAlchemy)."""
    def __init__(self):
        self._stock = {"Widget": 100, "Gadget": 20, "Cable": 300}
        self._orders: dict[str, Order] = {}

    def get_stock(self, item: str) -> int:
        return self._stock.get(item, 0)

    def deduct_stock(self, item: str, qty: int) -> None:
        self._stock[item] -= qty

    def save_order(self, order: Order) -> None:
        self._orders[order.order_id] = order

    def get_order(self, order_id: str) -> Optional[Order]:
        return self._orders.get(order_id)


# --------------------------------------------------------------- data processing layer
def validate_order_payload(payload: dict) -> Order:
    item, qty = payload.get("item"), payload.get("qty")
    if not item or not isinstance(item, str):
        raise OrderValidationError("item is required and must be a string")
    if not isinstance(qty, int) or qty <= 0:
        raise OrderValidationError("qty must be a positive integer")
    return Order(order_id=payload["order_id"], item=item, qty=qty)


# --------------------------------------------------------------- service layer
class OrderService:
    def __init__(self, db: InMemoryDatabase):
        self.db = db

    def place_order(self, payload: dict) -> Order:
        try:
            order = validate_order_payload(payload)
        except OrderValidationError as e:
            logger.warning(f"Rejected order {payload.get('order_id')}: {e}")
            raise

        available = self.db.get_stock(order.item)
        if order.qty > available:
            order.status = OrderStatus.REJECTED
            self.db.save_order(order)
            logger.error(f"Insufficient stock for {order.item}: wanted {order.qty}, have {available}")
            raise InsufficientStockError(f"{order.item}: wanted {order.qty}, have {available}")

        self.db.deduct_stock(order.item, order.qty)
        order.status = OrderStatus.FULFILLED
        self.db.save_order(order)
        logger.info(f"Order {order.order_id} fulfilled: {order.qty}x {order.item}")
        return order


# --------------------------------------------------------------- API layer (thin)
class OrderAPI:
    """The outermost layer -- in a real service this would be FastAPI route
    handlers. It only translates requests/responses; no business logic here."""
    def __init__(self, service: OrderService):
        self.service = service

    def post_order(self, payload: dict) -> dict:
        try:
            order = self.service.place_order(payload)
            return {"status": 200, "body": {"order_id": order.order_id, "status": order.status.value}}
        except OrderValidationError as e:
            return {"status": 400, "body": {"error": str(e)}}
        except InsufficientStockError as e:
            return {"status": 409, "body": {"error": str(e)}}
        except ServiceError as e:                    # catch-all for the domain hierarchy
            logger.exception("Unexpected service error")
            return {"status": 500, "body": {"error": "internal service error"}}


if __name__ == "__main__":
    api = OrderAPI(OrderService(InMemoryDatabase()))

    requests = [
        {"order_id": "O-1", "item": "Widget", "qty": 10},
        {"order_id": "O-2", "item": "Gadget", "qty": 999},     # insufficient stock
        {"order_id": "O-3", "item": "", "qty": 5},               # validation error
        {"order_id": "O-4", "item": "Cable", "qty": 50},
    ]
    for req in requests:
        print(req["order_id"], "->", api.post_order(req))
