from typing import Protocol


class Notifier(Protocol):
    def notify(self, message: str) -> bool:
        """Send a notification."""


def notify_all(notifiers, message):
    accepted = True
    for notifier in notifiers:
        accepted = notifier.notify(message) and accepted
    return accepted
