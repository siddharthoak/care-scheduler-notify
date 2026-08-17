from notifications import NotificationService


def test_notify_booked_appends_to_outbox():
    service = NotificationService()
    message = service.notify_booked("a1", "p1")
    assert message in service.outbox
    assert "confirmed" in message.subject.lower()


def test_notify_cancelled_appends_to_outbox():
    service = NotificationService()
    message = service.notify_cancelled("a1", "p1", "scheduling conflict")
    assert message in service.outbox
    assert "cancelled" in message.subject.lower()
    assert "scheduling conflict" in message.body


def test_notify_cancelled_includes_exact_reason():
    service = NotificationService()
    reasons = ["Patient had a family emergency", "Doctor recommended rescheduling", "Felt much better today"]
    for reason in reasons:
        message = service.notify_cancelled("a2", "p2", reason)
        assert message.patient_id == "p2"
        assert f"Reason: {reason}." in message.body

