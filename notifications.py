"""Appointment notifications for the care-scheduler platform.

No real email/SMS integration -- this is a demo project for exercising a
multi-repo AI pipeline (Driftbridge), not a production service. Messages
are formatted and appended to an in-memory outbox that a caller (or a test)
can inspect.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class OutboxMessage:
    patient_id: str
    subject: str
    body: str


class NotificationService:
    def __init__(self) -> None:
        self.outbox: list[OutboxMessage] = []

    def notify_booked(self, appointment_id: str, patient_id: str) -> OutboxMessage:
        message = OutboxMessage(
            patient_id=patient_id,
            subject="Appointment confirmed",
            body=f"Your appointment ({appointment_id}) is confirmed.",
        )
        self.outbox.append(message)
        return message

    def notify_cancelled(self, appointment_id: str, patient_id: str, cancellation_reason: str) -> OutboxMessage:
        message = OutboxMessage(
            patient_id=patient_id,
            subject="Appointment cancelled",
            body=f"Your appointment ({appointment_id}) has been cancelled. Reason: {cancellation_reason}.",
        )
        self.outbox.append(message)
        return message
