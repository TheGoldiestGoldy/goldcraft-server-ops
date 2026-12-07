"""Pure decision logic for idempotent bridge-side graceful-stop requests."""


def stop_request_decision(
    stop_requested_pid: int | None,
    current_pid: int | None,
) -> str:
    """Return whether a stop is new, already pending, or already complete."""
    if current_pid is None:
        return "already_stopped"
    if stop_requested_pid == current_pid:
        return "already_stopping"
    return "send"
