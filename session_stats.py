"""Session statistics tracking for SF Survival game."""

from typing import List, Dict, Any, Optional

# Store session statistics with a reasonable limit
_session_history: List[Dict[str, Any]] = []

# Configuration constants
MAX_RECENT_CHOICES = 5
REPUTATION_MULTIPLIER = 10
MAX_STRESS_SCORE = 100
MAX_HISTORY_SIZE = 100


def _get_recent_choices(choices: List[str]) -> List[str]:
    """Get the most recent choices, up to MAX_RECENT_CHOICES, in reverse chronological order."""
    if not choices:
        return []

    recent_choices = choices[-MAX_RECENT_CHOICES:] if len(choices) > MAX_RECENT_CHOICES else choices[:]
    return list(reversed(recent_choices))


def _calculate_score(money: int, reputation: int, stress: int) -> int:
    """Calculate the player's score based on money, reputation, and stress levels."""
    score = money + (reputation * REPUTATION_MULTIPLIER) + (MAX_STRESS_SCORE - stress)
    return max(0, score)  # Ensure score is never negative


def session_stats(choices_made: List[str], money: int, reputation: int, stress: int) -> Dict[str, Any]:
    """
    Record and return session statistics.

    Args:
        choices_made: List of all choices made during the session
        money: Current money amount
        reputation: Current reputation level
        stress: Current stress level

    Returns:
        Dictionary containing recent choices, score, and total choice count
    """
    recent_choices = _get_recent_choices(choices_made)
    score = _calculate_score(money, reputation, stress)

    stats = {
        "recent_choices": recent_choices,
        "score": score,
        "total_choices": len(choices_made)
    }

    _session_history.append(stats)

    # Maintain history size limit
    if len(_session_history) > MAX_HISTORY_SIZE:
        _session_history.pop(0)

    return stats


def get_last_stats() -> Optional[Dict[str, Any]]:
    """Return the most recent session statistics, or None if no stats exist."""
    return _session_history[-1] if _session_history else None
