# SkyNRG PMO Action and Decision Tracker

Synthetic learning project built in December 2026 to practise PMO methods for the SkyNRG IT/OT Project Management Office Internship. All data is invented for learning, with no SkyNRG, SAP or employer data used.

Meeting, workshop, action and decision tracking for a PMO, with owners, due dates, overdue escalation and a clear decision log for governance reviews.

## What it does

- Deterministic Python using only the standard library, with small typed data classes and pure summary functions.
- Clear console output that a PMO intern could copy into a weekly dashboard, meeting brief or steering update.
- Unit tests covering the core rules, edge cases and summary counts, so changes stay safe and reviewable.

## Run

```bash
python3 main.py
python3 -m unittest -v
```

## Design

```mermaid
flowchart LR
    A[Synthetic project data] --> B[Validation and scoring rules]
    B --> C[Summary functions]
    C --> D[Dashboard or meeting brief]
    C --> E[Unit tests]
```

## Skills practised

Project planning, milestones, dependencies, dashboards, reporting, governance, documentation, Microsoft 365 style reporting, Excel friendly metrics, Asana style task tracking, and AI and Microsoft Copilot curiosity for digital improvement.
