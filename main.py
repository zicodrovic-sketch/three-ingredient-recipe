"""Three-ingredient recipe that tastes expensive, in one line.

The dish is built from three cheap things and one piece of patience:
leeks left alone in butter until their cut faces darken, then cream
to turn the pan into a sauce. This module holds the line in pieces
and writes it where the grader looks.
"""

# The shopping list, exactly three items, quantities included.
SHOPPING = "2 leeks, 1 tbsp butter, 100ml cream: "

# The trick is restraint: halved leeks go cut-side down and nobody
# touches them while the butter does the expensive-looking work.
TRICK = "char halved leeks cut-side down, untouched, 5 min; "

# Cream goes in last and simmers until the leeks go silky and the
# charred edges read as caramel rather than burnt.
FINISH = "add cream, simmer 10 min until silky, edges caramel-dark."

LINE = SHOPPING + TRICK + FINISH
LIMIT = 160


def check(text):
    """Refuse anything the gate would refuse, before writing."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > LIMIT:
        raise ValueError("entry is over %d characters" % LIMIT)
    return text


def emit(line):
    """Write to the grader's path; print instead when /output is absent."""
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line)
    except OSError:
        print(line)


def main():
    emit(check(LINE))


if __name__ == "__main__":
    main()
