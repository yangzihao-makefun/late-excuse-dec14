import os

# Late-excuse entry: the elevator as a gossip column.
# It stopped at every floor, somebody leaned in, somebody
# gasped, and leaving mid-story would have been rude.
# The joke is manners weaponised against a schedule:
# nobody can argue with being raised properly, even
# when the real culprit is a lift with no filter.
# Revision: kept the deadpan, trimmed nothing that
# carries the punchline.
LINE = (
    "Sorry I'm late \u2014 my elevator stopped at every floor to "
    "gossip, and I was raised never to interrupt."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
