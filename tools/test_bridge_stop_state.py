#!/usr/bin/env python3
"""Regression tests for bridge-side graceful-stop idempotency."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "automation"))
from stop_state import stop_request_decision


CASES = (
    (None, None, "already_stopped", "no server process"),
    (None, 1234, "send", "first request for a running process"),
    (1234, 1234, "already_stopping", "duplicate request for the same process"),
    (1234, 5678, "send", "new process after an earlier stop request"),
    (1234, None, "already_stopped", "process exited before a repeated request"),
)

for requested_pid, current_pid, expected, label in CASES:
    actual = stop_request_decision(requested_pid, current_pid)
    if actual != expected:
        raise AssertionError(
            f"{label}: expected {expected!r}, received {actual!r}"
        )

print(f"Bridge stop-idempotency tests passed ({len(CASES)} cases).")
