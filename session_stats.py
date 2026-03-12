from typing import List, Dict, Optional

session_data = []

def copy_choices(choices: List[str]) -> List[str]:
    """Copy the choices list to avoid mutation."""
    return choices.copy()

def calculate_score(money: int, reputation: int, stress: int) -> int:
    """Calculate game score based on stats."""
    # Score = money + (reputation * 10) + (100 - stress)
    return money + (reputation * 10) + (100 - stress)

def session_stats(choices_made: List[str], money: int, reputation: int, stress: int) -> Dict:
    """
    Generate session statistics including recent choices, score, and total choices.

    Args:
        choices_made: List of all choices made by player
        money: Current money value
        reputation: Current reputation value
        stress: Current stress value

    Returns:
        Dictionary with recent_choices, score, and total_choices
    """
    recent_choices = copy_choices(choices_made)
    if len(recent_choices) > 5:
        recent_choices = recent_choices[-5:]
    recent_choices = list(reversed(recent_choices))

    score = calculate_score(money, reputation, stress)
    if score < 0:
        score = 0

    stats = {
        "recent_choices": recent_choices,
        "score": score,
        "total_choices": len(choices_made)
    }

    session_data.append(stats)
    if len(session_data) > 100:
        session_data.pop(0)

    return stats

def get_last_stats() -> Optional[Dict]:
    """
    Get the most recent session statistics.

    Returns:
        Most recent stats dictionary or None if no data exists
    """
    if len(session_data) == 0:
        return None
    return session_data[-1]
