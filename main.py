"""PMO action and decision tracker, deterministic standard library only."""
from dataclasses import dataclass
from datetime import date

@dataclass
class Action:
    title: str
    owner: str
    due: date
    status: str = "open"
    meeting: str = "weekly PMO"

    def is_overdue(self, today):
        return self.status == "open" and self.due < today

@dataclass
class Decision:
    title: str
    decided_by: str
    decided_on: date
    rationale: str

def overdue_actions(actions, today):
    return sorted([a for a in actions if a.is_overdue(today)], key=lambda a: a.due)

def completion_rate(actions):
    if not actions:
        return 0.0
    done = sum(1 for a in actions if a.status == "done")
    return round(100 * done / len(actions), 1)

def meeting_brief(actions, decisions, today):
    return {
        "open": sum(1 for a in actions if a.status == "open"),
        "overdue": [a.title for a in overdue_actions(actions, today)],
        "completion_rate_pct": completion_rate(actions),
        "recent_decisions": [d.title for d in sorted(decisions, key=lambda d: d.decided_on)[-3:]],
    }

def sample_data():
    actions = [
        Action("Confirm SAP test environment access", "IT lead", date(2027, 2, 20)),
        Action("Share workshop agenda with OT team", "PMO intern", date(2027, 2, 18), "done"),
        Action("Approve dashboard data owners", "Digital lead", date(2027, 2, 25)),
        Action("Close vendor contract question", "Procurement", date(2027, 2, 10)),
    ]
    decisions = [
        Decision("Use weekly PMO dashboard review", "Steering group", date(2027, 2, 15), "One reporting rhythm"),
        Decision("Pilot Copilot with finance team first", "Digital lead", date(2027, 2, 16), "Clear use cases"),
    ]
    return actions, decisions

if __name__ == "__main__":
    actions, decisions = sample_data()
    print(meeting_brief(actions, decisions, date(2027, 2, 22)))
