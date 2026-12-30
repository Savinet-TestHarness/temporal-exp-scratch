"""String helpers."""


def normalize_space(text):
    """Collapse runs of whitespace into single spaces and strip the ends."""
    return " ".join(text.split())


def title_case(text):
    """Return text with the first letter of each word capitalized and rest lowercase."""
    normalized = normalize_space(text)
    words = normalized.split()
    return " ".join(word[0].upper() + word[1:].lower() if word else "" for word in words)
