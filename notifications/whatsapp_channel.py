"""WhatsApp delivery - the extension added AFTER the baseline.

Added as a brand-new file. NotificationChannel, NotificationDispatcher and
the Email/SMS/Push channels were not edited to make this work.
(Simulated: a real build would call the WhatsApp Business API.)
"""
from notifications.channel import DeliveryResult, Notification, NotificationChannel


class WhatsAppChannel(NotificationChannel):
    name = "whatsapp"

    def __init__(self) -> None:
        self.outbox: list[Notification] = []

    def send(self, notification: Notification) -> DeliveryResult:
        self.outbox.append(notification)
        print(f"[WHATSAPP] -> {notification.recipient}: "
              f"*{notification.subject}* {notification.body}")
        return DeliveryResult(self.name, True, f"messaged {notification.recipient}")
