"""The one abstraction every notification channel depends on.

The dispatcher only ever talks to this interface, so it never needs to know
which concrete channels (email, SMS, push, ...) exist.
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class Notification:
    """A message about a campus event, addressed to one recipient."""

    recipient: str
    subject: str
    body: str


@dataclass(frozen=True)
class DeliveryResult:
    """What happened when one channel tried to deliver one notification."""

    channel: str
    success: bool
    detail: str = ""


class NotificationChannel(ABC):
    """A pluggable way of delivering a notification (the Strategy interface)."""

    #: Short, human-readable channel name used in logs and results.
    name: str = "channel"

    @abstractmethod
    def send(self, notification: Notification) -> DeliveryResult:
        """Deliver *notification* and report the outcome."""
        raise NotImplementedError
