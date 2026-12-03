"""Fans one notification out to every configured channel.

The dispatcher knows nothing about email, SMS or push. It is handed a list of
NotificationChannel objects when it is built and calls send() on each one.
Adding a channel therefore means writing a new class, not editing this one.
"""
from typing import Iterable

from notifications.channel import DeliveryResult, Notification, NotificationChannel


class NotificationDispatcher:
    def __init__(self, channels: Iterable[NotificationChannel]) -> None:
        self._channels = list(channels)

    @property
    def channel_names(self) -> list[str]:
        return [channel.name for channel in self._channels]

    def notify(self, notification: Notification) -> list[DeliveryResult]:
        """Send *notification* through every channel.

        A failure in one channel is recorded and does not stop the others,
        so a broken SMS gateway cannot block the email.
        """
        results: list[DeliveryResult] = []
        for channel in self._channels:
            try:
                results.append(channel.send(notification))
            except Exception as error:  # isolate each channel's failure
                results.append(DeliveryResult(channel.name, False, str(error)))
        return results
