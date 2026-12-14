from pathlib import Path

EXCUSE_SETUP = "Sorry, I overslept: my dream had a loading screen"
EXCUSE_PUNCHLINE = "and I politely waited for it to finish installing Monday."
ENTRY = ", ".join((EXCUSE_SETUP, EXCUSE_PUNCHLINE))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
