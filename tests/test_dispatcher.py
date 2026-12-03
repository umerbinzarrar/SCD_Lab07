"""Behaviour tests: the dispatcher fans out to every channel it is given."""
from notifications.channel import DeliveryResult, Notification, NotificationChannel
from notifications.dispatcher import NotificationDispatcher
from notifications.email_channel import EmailChannel
from notifications.push_channel import PushChannel
from notifications.sms_channel import SMSChannel

NOTE = Notification("student-1", "Seminar reminder", "Starts at 10 AM in Room 4.")


def test_every_configured_channel_receives_the_notification():
    email, sms, push = EmailChannel(), SMSChannel(), PushChannel()
    results = NotificationDispatcher([email, sms, push]).notify(NOTE)

    assert [r.channel for r in results] == ["email", "sms", "push"]
    assert all(r.success for r in results)
    assert email.outbox == [NOTE]
    assert push.outbox == [NOTE]
    assert sms.outbox == ["Seminar reminder: Starts at 10 AM in Room 4."]


def test_sms_is_truncated_to_one_segment():
    sms = SMSChannel()
    sms.send(Notification("student-1", "Long", "x" * 500))
    assert len(sms.outbox[0]) == SMSChannel.MAX_LENGTH


def test_dispatcher_works_with_any_channel_it_has_never_heard_of():
    """The dispatcher depends only on the interface, not on concrete classes."""

    class RecordingChannel(NotificationChannel):
        name = "recorder"

        def __init__(self):
            self.seen = []

        def send(self, notification):
            self.seen.append(notification)
            return DeliveryResult(self.name, True)

    recorder = RecordingChannel()
    NotificationDispatcher([recorder]).notify(NOTE)
    assert recorder.seen == [NOTE]


def test_one_failing_channel_does_not_block_the_others():
    class BrokenChannel(NotificationChannel):
        name = "broken"

        def send(self, notification):
            raise ConnectionError("gateway down")

    email = EmailChannel()
    results = NotificationDispatcher([BrokenChannel(), email]).notify(NOTE)

    assert results[0] == DeliveryResult("broken", False, "gateway down")
    assert results[1].success
    assert email.outbox == [NOTE]


def test_no_channels_means_no_deliveries():
    assert NotificationDispatcher([]).notify(NOTE) == []
