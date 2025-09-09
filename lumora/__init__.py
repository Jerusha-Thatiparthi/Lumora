"""
Lumora package initializer.

Keeps package metadata and exposes a lightweight `run_lumora` wrapper
that lazy-imports the real runner from lumora.main.
"""

__all__ = ["__version__", "run_lumora"]

__version__ = "0.1.0"

def run_lumora(*args, **kwargs):
    """
    Lazy wrapper to start Lumora.
    Usage:
        from lumora import run_lumora
        run_lumora()
    """
    # lazy import so we don't import audio/tts libs on plain `import lumora`
    from .main import run_lumora as _run
    return _run(*args, **kwargs)
