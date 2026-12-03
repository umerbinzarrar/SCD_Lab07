"""Demo / composition root for the Campus Event notification system.

This is the single place that decides WHICH channels are active. The core
classes in notifications/ never change when a channel is added; only this
list of objects does.
"""
from notifications.channel import Notification
from notifications.dispatcher import NotificationDispatcher
from notifications.email_channel import EmailChannel
from notifications.push_channel import PushChannel
from notifications.sms_channel import SMSChannel
from notifications.whatsapp_channel import WhatsAppChannel


def build_dispatcher() -> NotificationDispatcher:
    channels = [
        EmailChannel(),
        SMSChannel(),
        PushChannel(),
        WhatsAppChannel(),
    ]
    return NotificationDispatcher(channels)


def main() -> None:
    dispatcher = build_dispatcher()
    print("Active channels:", ", ".join(dispatcher.channel_names))
    print()

    notification = Notification(
        recipient="FA23-BSE-081",
        subject="Tech Talk moved to Hall B",
        body="The AI in Software Design talk on Friday is now in Hall B at 2 PM.",
    )
    results = dispatcher.notify(notification)

    print()
    for result in results:
        status = "OK  " if result.success else "FAIL"
        print(f"{status} {result.channel:<9} {result.detail}")


if __name__ == "__main__":
    main()
