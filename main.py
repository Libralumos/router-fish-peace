from pathlib import Path

SEGMENTS = [
    "I don't die at 9:04 p.m. by accident;",
    "that's when your upstairs neighbor microwaves fish again, and I choose peace.",
]
ENTRY = " ".join(SEGMENTS)


def write_entry():
    destination = Path("/output") / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
