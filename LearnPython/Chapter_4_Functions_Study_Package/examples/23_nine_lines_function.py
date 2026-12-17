"""Chapter 4.9 — Check Your Understanding: threelines() and ninelines() (pp. 99–100)."""

def threelines():
    """Print three blank lines."""
    print()
    print()
    print()

def ninelines():
    """Use threelines() three times to print nine blank lines."""
    threelines()
    threelines()
    threelines()

# Three calls to ninelines() produce 27 blank lines in total.
ninelines()
ninelines()
ninelines()
