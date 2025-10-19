"""
Example atom demonstrating AINA structure.

Pure function with no external dependencies.
"""


def run(value: str) -> dict:
    """
    Example atom function.

    Args:
        value: Input value to process

    Returns:
        Dictionary with success flag and processed value

    Example:
        >>> result = run("hello")
        >>> result['success']
        True
        >>> result['value']
        'HELLO'
    """
    return {
        'success': True,
        'value': value.upper(),
        'length': len(value),
    }
