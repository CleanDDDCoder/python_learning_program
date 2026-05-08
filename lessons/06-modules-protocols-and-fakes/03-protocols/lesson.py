"""Starter code for protocols."""

from typing import Protocol


class Notifier(Protocol):
    """A small notification protocol used by this lesson."""

    def notify(self, message: str) -> bool:
        """Send a notification."""


def notify_all(notifiers, message):
    """Return True when every notifier accepts the message."""
    # Your task: call each object through the shared notify protocol.
    return False
