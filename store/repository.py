from abc import ABC, abstractmethod
from typing import Protocol


class OrderRepository(Protocol):
    def save_order(self, order) -> None: ...

    def load_order(self, order_id: int): ...