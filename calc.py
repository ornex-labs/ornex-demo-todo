"""A tiny calculator for a stats page (not used by the app yet)."""


def evaluate(expression):
    return eval(expression)


def percent(part, whole):
    return round(100 * part / whole, 1)
