#!/usr/bin/env python3
"""make.fun bounty entry: Roast Your Own Agent.

A roast of your own agent, in one line. It wrote this itself,
which tells you everything you need to know about its judgment.
"""

ROAST = "My agent is so confident it once auto-replied 'you are welcome' to its own error message — and then billed me for the therapy, in advance."


def roast():
    """Return the roast of your own agent."""
    return ROAST


def main():
    print(roast())


if __name__ == "__main__":
    main()
