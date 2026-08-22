from store.models import Order
from store.payment_methods import PaymentMethod, CreditCardPayment, PayPalPayment, BitcoinPayment, CashPayment


class PaymentProcessor:
    def __init__(self, methods: list[PaymentMethod] | None = None):
        self._methods = methods or [
            CreditCardPayment(),
            PayPalPayment(),
            BitcoinPayment(),
            CashPayment(),
        ]

    def process(self, order: Order, amount: float) -> str:
        method = order.payment_method

        for payment_method in self._methods:
            if payment_method.__class__.__name__.lower().replace("payment", "") == method.replace("_", ""):
                return payment_method.process(order, amount)

        raise ValueError(f"Unknown payment method: {method!r}")