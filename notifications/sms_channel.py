"""SMS delivery (simulated: a real build would call an SMS gateway)."""
from notifications.channel import DeliveryResult, Notification, NotificationChannel


class SMSChannel(NotificationChannel):
    name = "sms"
    MAX_LENGTH = 160  # a single SMS segment

    def __init__(self) -> None:
        self.outbox: list[str] = []

    def send(self, notification: Notification) -> DeliveryResult:
        text = f"{notification.subject}: {notification.body}"[: self.MAX_LENGTH]
        self.outbox.append(text)
        print(f"[SMS] -> {notification.recipient}: {text}")
        return DeliveryResult(self.name, True, f"texted {notification.recipient}")
