"""Your Fridge Writes Your Dating Profile — one-line entry."""

PROFILE = (
    "Date Daniel, 38: he's kept one pickle jar since 2021 "
    "'for the brine' — and somehow I'm the one who can't let things go."
)


def profile_line() -> str:
    return PROFILE


def main() -> None:
    print(profile_line())


if __name__ == "__main__":
    main()
