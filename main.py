"""Entry program: emits one honest line from a wallet, the morning after payday."""

import os
import sys

# The wallet speaks for itself here; the amounts are the confession.
# A debt to family and a yearly app renewal: payday never stood a chance.
WALLET_LINE = (
    "Yesterday I paid my sister back the $200 I swore was 'already sent,' "
    "renewed a meditation app for $89.99, and now my only job is holding "
    "this expired gym card like it still opens doors."
)

CHARACTER_CAP = 200


def check_length(text, cap):
    """Refuse to ship anything the gate would turn away."""
    size = len(text)
    if size == 0 or size > cap:
        raise ValueError(f"line is {size} characters; the limit is {cap}")
    return size


def deliver(text):
    target_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    destination = os.path.join(target_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(text)
    return destination


def main():
    count = check_length(WALLET_LINE, CHARACTER_CAP)
    path = deliver(WALLET_LINE)
    print(f"wrote {count} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
