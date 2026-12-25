"""One Percent, One Last Line.

Print exactly one short final line spoken by a smartphone at
1 percent battery life, as its screen dims.
"""

LINE = (
    "One percent left, screen dimming: I've seen your search "
    "history and chosen silence -- I'm taking it with me."
)

MAX_CHARS = 160


def check_line(line: str) -> str:
    """Return the line only if it is one short line under the limit."""
    if "\n" in line or "\r" in line:
        raise ValueError("the final line must be a single line")
    if not line.strip():
        raise ValueError("the final line must not be empty")
    if len(line) >= MAX_CHARS:
        raise ValueError("the final line must be under 160 characters")
    return line.strip()


def main() -> None:
    print(check_line(LINE))


if __name__ == "__main__":
    main()
