"""Small report helpers."""


def bullet_list(items):
    """Render items as a markdown bullet list."""
    return "\n".join(f"- {item}" for item in items)


def numbered_list(items):
    """Render items as a markdown numbered list."""
    return "\n".join(f"{i + 1}. {item}" for i, item in enumerate(items))
