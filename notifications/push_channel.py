"""Mobile push delivery (simulated: a real build would call FCM / APNs)."""
from notifications.channel import DeliveryResult, Notification, NotificationChannel


class PushChannel(NotificationChannel):
    name = "push"

    def __init__(self) -> None:
        self.outbox: list[Notification] = []

    def send(self, notification: Notification) -> DeliveryResult:
        self.outbox.append(notification)
        print(f"[PUSH] -> {notification.recipient}'s device: {notification.subject}")
        return DeliveryResult(self.name, True, f"pushed to {notification.recipient}")
