# care-scheduler-notify

Appointment notifications for the care-scheduler platform -- formats
booking/cancellation messages into an in-memory outbox (no real email/SMS
integration; this is a demo project for exercising a multi-repo AI
pipeline, not a production service).

One of four repos in a multi-repo Driftbridge demo:

- [care-scheduler-db](https://github.com/siddharthoak/care-scheduler-db) -- data models + repository
- [care-scheduler-api](https://github.com/siddharthoak/care-scheduler-api) -- booking/cancellation logic
- [care-scheduler-ui](https://github.com/siddharthoak/care-scheduler-ui) -- patient-facing forms
- **care-scheduler-notify** (this repo) -- appointment notifications

Run tests: `pytest`
