from datetime import datetime

MORNING = "Good morning"
AFTERNOON = "Good afternoon"
EVENING = "Good evening"


def get_greeting() -> str:
    """Greets according to the current time of day."""
    now = datetime.now()

    if now.hour < 12:
        return MORNING
    elif now.hour < 18:
        return AFTERNOON
    else:
        return EVENING
