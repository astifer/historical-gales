"""UTC minutes since midnight for the two 1881 observation formats."""


def imma_minute(code):
    """IMMA HR stores hundredths of an hour. Round to the nearest minute."""
    hour, fraction = divmod(int(code), 100)
    if not 0 <= hour < 24:
        raise ValueError(f"invalid IMMA HR {code!r}")
    return 60 * hour + (3 * fraction + 2) // 5


def hhmm_minute(code):
    """ISPD observation timestamps end in HHMM."""
    hour, minute = divmod(int(code), 100)
    if not 0 <= hour < 24 or minute >= 60:
        raise ValueError(f"invalid ISPD HHMM {code!r}")
    return 60 * hour + minute
