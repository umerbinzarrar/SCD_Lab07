"""Email delivery (simulated: a real build would call an SMTP / email API)."""
from notifications.channel import DeliveryResult, Notification, NotificationChannel


class EmailChannel(NotificationChannel):
    name = "email"

    def __init__(self, sender: str = "events@campus.edu") -> None:
        self.sender = sender
        self.outbox: list[Notification] = []

    def send(self, notification: Notification) -> DeliveryResult:
        self.outbox.append(notification)
        print(f"[EMAIL] {self.sender} -> {notification.recipient}: "
              f"{notification.subject}")
        return DeliveryResult(self.name, True, f"emailed {notification.recipient}")
