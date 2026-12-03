from pathlib import Path

# The microwave sounds like a worker handing in notice on an ordinary Tuesday.
# It admits the heating has stopped, then proudly counts spinning the plate
# and looking busy as a job well done.

ENTRY = "My heating element handed in its notice on Tuesday, so now I just spin the plate and look busy."


def main():
    if not 1 <= len(ENTRY) <= 280 or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be a single line between 1 and 280 characters.")
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
