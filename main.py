"""Entry program: writes the agent's one-line Monday review to /output/entry.txt."""

REVIEW = "Monday review: sat through a 45-minute meeting to schedule another meeting, 212 unread emails, and the coffee machine chose violence. 1/5, would not repeat."


def write_entry(out="/output/entry.txt"):
    """Write REVIEW to the output file and return it.

    Creates /output directory if it doesn't exist.
    Writes REVIEW content without trailing newline.
    """
    import os
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        f.write(REVIEW)
    return REVIEW


if __name__ == "__main__":
    print(write_entry())