"""Extract blind levels from OCR text."""

from __future__ import annotations

import re

# Match with explicit "blinds" keyword prefix
_LABELED_PATTERN = re.compile(
    r"(?:blinds?|bl)\s*:?\s*"
    r"[\$]?(?P<sb>[\d,]+(?:\.\d{1,2})?)"
    r"\s*[/\\|]\s*"
    r"[\$]?(?P<bb>[\d,]+(?:\.\d{1,2})?)",
    re.IGNORECASE,
)

# Match bare $SB/BB or SB/BB patterns (e.g. "$25/50", "100/200")
_BARE_PATTERN = re.compile(
    r"[\$](?P<sb>[\d,]+(?:\.\d{1,2})?)"
    r"\s*[/\\|]\s*"
    r"[\$]?(?P<bb>[\d,]+(?:\.\d{1,2})?)",
    re.IGNORECASE,
)


def parse_blinds(text: str) -> tuple[float, float] | None:
    """Extract small blind and big blind from raw OCR text.

    Looks for patterns like ``Blinds: 50/100``, ``$25/50``,
    ``$100/$200``, or ``BL 25/50``.  The first two numbers
    separated by ``/`` are taken as small blind / big blind.

    Parameters
    ----------
    text:
        Raw OCR output containing blind level information.

    Returns
    -------
    tuple or None
        ``(small_blind, big_blind)`` if found, otherwise ``None``.
    """
    # Try labeled pattern first (more specific)
    match = _LABELED_PATTERN.search(text)
    if match is None:
        match = _BARE_PATTERN.search(text)
    if match is None:
        return None
    sb = float(match.group("sb").replace(",", ""))
    bb = float(match.group("bb").replace(",", ""))
    return (sb, bb)
