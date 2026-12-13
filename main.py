"""Write the override excuse for the 400-line hello-world config."""

from pathlib import Path

EXCUSE = (
    "My agent needed 400 lines of config to say hello world: one line "
    "to turn the greeting on, and 399 to turn everything else back off."
)


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
