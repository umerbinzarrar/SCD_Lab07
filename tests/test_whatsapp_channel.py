"""The new channel plugs into the UNCHANGED dispatcher."""
from main import build_dispatcher
from notifications.channel import Notification
from notifications.dispatcher import NotificationDispatcher
from notifications.email_channel import EmailChannel
from notifications.whatsapp_channel import WhatsAppChannel

NOTE = Notification("student-1", "Hackathon", "Registration closes tonight.")


def test_whatsapp_receives_notification_alongside_existing_channels():
    email, whatsapp = EmailChannel(), WhatsAppChannel()
    results = NotificationDispatcher([email, whatsapp]).notify(NOTE)

    assert [r.channel for r in results] == ["email", "whatsapp"]
    assert all(r.success for r in results)
    assert whatsapp.outbox == [NOTE]


def test_app_wiring_now_includes_whatsapp():
    assert build_dispatcher().channel_names == ["email", "sms", "push", "whatsapp"]
