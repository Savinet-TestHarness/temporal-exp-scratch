"""String helpers."""


def normalize_space(text):
    """Collapse runs of whitespace into single spaces and strip the ends."""
    return " ".join(text.split())


def title_case(text):
    """Return text with first letter of each word capitalized and rest lowercased."""
    words = [word[0].upper() + word[1:].lower() if word else word for word in text.split()]
    return normalize_space(" ".join(words))
