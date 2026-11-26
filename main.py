"""Funniest Cat Voicemail Greeting.

Writes one original voicemail greeting, recorded by a cat, to
/output/entry.txt (or $OUTPUT_DIR/entry.txt when set).
"""

import os

# The greeting: a snooty cat receptionist, obsessed with boxes,
# who treats 4am feeding time as a standing appointment.
ENTRY = (
    "You've reached Mittens. I'm in a box, taking no calls. "
    "Leave a message, or better, feed me. It's 4am somewhere."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("Wrote %d characters to %s" % (len(ENTRY), path))


if __name__ == "__main__":
    main()
