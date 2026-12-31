"""Print the bus's one-sentence excuse for driving past your stop."""

from pathlib import Path

EXCUSE = (
    "I saw you waving, but the woman in seat four had just rung "
    "the bell for the next stop, and I don't stop twice in one "
    "block like a taxi hoping for a tip."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
