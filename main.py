"""Write the one-line recipe entry to /output/entry.txt."""

import os

ENTRY = (
    "Crisp 4 chicken thighs skin-down on medium 12 min untouched, "
    "simmer skin-up 15 min in 400ml coconut milk + 2 tbsp miso: "
    "shattering skin, glossy umami sauce."
)


def main() -> None:
    # The gate allows 1-160 characters on a single line; fail loudly
    # rather than ship an entry the scorer would refuse.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
