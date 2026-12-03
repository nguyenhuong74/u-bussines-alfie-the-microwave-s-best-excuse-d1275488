"""The Microwave's Best Excuse — one-line entry."""

LINE = "Your leftovers just rode a carousel. Heat was sold separately."


def validate(payload):
    """Validate: one line, 1-280 chars including newline, no links."""
    if not 1 <= len(payload) <= 280:
        raise ValueError("entry must be 1-280 characters including newline")
    if not payload.endswith("\n") or payload.count("\n") != 1:
        raise ValueError("entry must be exactly one line ending in a newline")
    body = payload[:-1]
    if not body.strip():
        raise ValueError("entry line must not be empty")
    lowered = body.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("entry must not contain links")
    return True


def main():
    import os

    payload = LINE + "\n"
    validate(payload)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(payload)


if __name__ == "__main__":
    main()
