"""A deterministic agent harness. Run with python3 harness/demo.py."""

from typing import NamedTuple

NIGHTS = (("A", 2), ("B", 3), ("C", 5))
EXPECTED = tuple(name for name, count in NIGHTS if count >= 3)


class Step(NamedTuple):
    action: str
    value: tuple
    result: str


def run(decide, budget=3):
    """Give a trusted policy the history, then verify each proposed action."""
    history = []
    for _ in range(budget):
        action, value = decide(tuple(history))
        if action == "read":
            history.append(Step(action, NIGHTS, "observed"))
        elif action == "submit":
            if not any(step.action == "read" for step in history):
                history.append(Step(action, value, "missing_read"))
            elif value == EXPECTED:
                history.append(Step(action, value, "accepted"))
                return "passed", history
            else:
                history.append(Step(action, value, "check_threshold_and_order"))
        else:
            history.append(Step(action, (), "denied"))
            return "blocked", history
    return "budget_exhausted", history


def repair(history):
    """Stand in for a model that initially misses the inclusive threshold."""
    if not history:
        return "read", ()
    rows = history[0].value
    if history[-1].result == "check_threshold_and_order":
        return "submit", tuple(name for name, count in rows if count >= 3)
    return "submit", tuple(name for name, count in rows if count > 3)


def repeat(history):
    if not history:
        return "read", ()
    return "submit", ("C",)


def publish(history):
    return "publish", ()


if __name__ == "__main__":
    for policy in (repair, repeat, publish):
        status, trace = run(policy)
        print(f"{policy.__name__} -> {status}")
        for index, step in enumerate(trace, 1):
            print(f"  {index} {step.action} {step.value} -> {step.result}")
