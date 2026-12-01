"""Week 5 student work: replace the three intentionally unsafe returns."""

import html
import secrets

SANDBOX_SESSION = "abc123"  # same session value vulnerable_app.py uses


def render_name(value: str) -> str:
    """Return text safe to insert into an HTML text node."""
    return html.escape(value)


def render_comment(value: str) -> str:
    """Return text safe to insert into an HTML text node."""
    return html.escape(value)


def allow_post(session_cookie: str | None, submitted_token: str, expected_token: str) -> bool:
    """Accept a comment only for the lab session with the matching secret token."""
    if session_cookie != SANDBOX_SESSION:
        return False
    if not submitted_token:
        return False
    if not secrets.compare_digest(submitted_token, expected_token):
        return False
    return True
