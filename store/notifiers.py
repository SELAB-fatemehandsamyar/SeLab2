from abc import ABC, abstractmethod
from typing import Protocol


class EmailNotifier(Protocol):
    def send_email(self, customer, message: str) -> None: ...


class SmsNotifier(Protocol):
    def send_sms(self, customer, message: str) -> None: ...


class PushNotifier(Protocol):
    def send_push(self, customer, message: str) -> None: ...


class ConsoleEmailNotifier:
    def send_email(self, customer, message: str) -> None:
        print(f"[email] to {customer.email}: {message}")


class ConsoleSmsNotifier:
    def send_sms(self, customer, message: str) -> None:
        print(f"[sms] to {customer.phone}: {message}")


class ConsolePushNotifier:
    def send_push(self, customer, message: str) -> None:
        print(f"[push] to {customer.name}: {message}")


class CompositeNotifier:
    def __init__(
        self,
        email_notifier: EmailNotifier | None = None,
        sms_notifier: SmsNotifier | None = None,
        push_notifier: PushNotifier | None = None,
    ):
        self._email = email_notifier
        self._sms = sms_notifier
        self._push = push_notifier

    def send_email(self, customer, message: str) -> None:
        if self._email:
            self._email.send_email(customer, message)

    def send_sms(self, customer, message: str) -> None:
        if self._sms:
            self._sms.send_sms(customer, message)

    def send_push(self, customer, message: str) -> None:
        if self._push:
            self._push.send_push(customer, message)