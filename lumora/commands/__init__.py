"""
Commands package initializer.

Expose command helpers with lazy wrappers. Add new command wrappers here
so callers can do `from lumora.commands import load_and_clean`.
"""

__all__ = ["load_and_clean"]

def load_and_clean(*args, **kwargs):
    """
    Lazy wrapper around lumora.commands.data_manager.load_and_clean
    Usage:
        from lumora.commands import load_and_clean
        load_and_clean()
    """
    from .data_manager import load_and_clean as _load_and_clean
    return _load_and_clean(*args, **kwargs)
