from abc import ABC, abstractmethod
from store.models import Order


class PaymentMethod(ABC):
    @abstractmethod
    def process(self, order: Order, amount: float) -> str:
        pass


class CreditCardPayment(PaymentMethod):
    def process(self, order: Order, amount: float) -> str:
        card = getattr(order, 'credit_card', '') or getattr(order.customer, 'credit_card', '')
        print(f"[payment] Charging card {card} {amount:.2f}")
        return f"paid_by_credit_card:{amount:.2f}"


class PayPalPayment(PaymentMethod):
    def process(self, order: Order, amount: float) -> str:
        email = order.customer.email
        print(f"[payment] Charging PayPal {email} {amount:.2f}")
        return f"paid_by_paypal:{amount:.2f}"


class BitcoinPayment(PaymentMethod):
    def process(self, order: Order, amount: float) -> str:
        address = getattr(order, 'bitcoin_address', '') or getattr(order.customer, 'bitcoin_address', '')
        print(f"[payment] Charging BTC {address} {amount:.2f}")
        return f"paid_by_bitcoin:{amount:.2f}"


class CashPayment(PaymentMethod):
    def process(self, order: Order, amount: float) -> str:
        print(f"[payment] Cash payment from {order.customer.name} {amount:.2f}")
        return f"paid_by_cash:{amount:.2f}"