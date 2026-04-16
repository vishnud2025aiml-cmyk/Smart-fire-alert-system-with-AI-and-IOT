import time

def alert_cooldown(last_time, cooldown):
    """
    Returns True if cooldown time has passed.
    Prevents multiple alerts for the same fire immediately.
    """
    return (time.time() - last_time) > cooldown