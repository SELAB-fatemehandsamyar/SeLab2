from store.notifiers import CompositeNotifier, ConsoleEmailNotifier, ConsoleSmsNotifier, ConsolePushNotifier


class NotificationService:
    def __init__(self):
        self._notifier = CompositeNotifier(
            email_notifier=ConsoleEmailNotifier(),
            sms_notifier=ConsoleSmsNotifier(),
            push_notifier=ConsolePushNotifier(),
        )

    def send_email(self, customer, message: str) -> None:
        self._notifier.send_email(customer, message)

    def send_sms(self, customer, message: str) -> None:
        self._notifier.send_sms(customer, message)

    def send_push(self, customer, message: str) -> None:
        self._notifier.send_push(customer, message)