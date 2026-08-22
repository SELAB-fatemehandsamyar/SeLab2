from store.models import BundleOrder, Customer, Order, OrderItem
from store.order_service import OrderService
from store.payment import PaymentProcessor
from store.payment_methods import CreditCardPayment, PayPalPayment, BitcoinPayment, CashPayment
from store.pricing import DiscountCalculator
from store.notification import NotificationService
from store.storage import MySqlDatabase


def build_demo_orders():
    vip = Customer(
        id=1, name="Alice", email="alice@example.com",
        phone="555-0100", is_vip=True,
    )
    regular = Customer(
        id=2, name="Bob", email="bob@example.com", phone="555-0199",
    )

    laptop = Order(
        id=101, customer=vip, payment_method="credit_card",
        items=[OrderItem(1, "Laptop", 999.99, 1),
               OrderItem(2, "Mouse", 25.00, 1)],
    )
    laptop.credit_card = "4111 1111 1111 1111"

    books = Order(
        id=102, customer=regular, payment_method="paypal",
        items=[OrderItem(3, "Clean Code", 45.00, 2),
               OrderItem(4, "Pragmatic Programmer", 40.00, 2)],
    )

    cash_order = Order(
        id=104, customer=regular, payment_method="cash",
        items=[OrderItem(5, "Book", 20.00, 1)],
    )

    bundle = BundleOrder(id=103, customer=vip, orders=[laptop, books])
    bundle.payment_method = "credit_card"
    bundle.credit_card = "4111 1111 1111 1111"

    return laptop, books, bundle, cash_order


def main() -> None:
    payment_processor = PaymentProcessor([
        CreditCardPayment(),
        PayPalPayment(),
        BitcoinPayment(),
        CashPayment(),
    ])

    service = OrderService(
        discount_calculator=DiscountCalculator(),
        payment_processor=payment_processor,
        notification=NotificationService(),
        repository=MySqlDatabase(),
    )

    laptop, books, bundle, cash_order = build_demo_orders()

    print(">>> Checkout a simple order")
    service.process_order(laptop)

    print("\n>>> Checkout a bundle of two orders")
    service.process_order(bundle)

    print("\n>>> Checkout with cash payment")
    service.process_order(cash_order)


if __name__ == "__main__":
    main()