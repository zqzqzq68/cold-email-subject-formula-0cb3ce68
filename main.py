"""Write the cold-email subject-line formula entry to /output/entry.txt.

The formula forces five concrete slots: the recipient's name, a recent move
the sender actually noticed, a measured result, a peer company that got it,
and the timeframe. The filled example follows the formula word for word, so
a busy stranger sees relevance, proof, and a low-pressure question at a
glance, and an outreach team can refill every slot for the next recipient.
"""

import os

ENTRY = (
    "Formula: {Name}, saw {recent move} — we {result} for {peer} "
    "in {time}. Worth a look?\n"
    "Example: Maya, saw Northwind opened 3 Austin clinics — we cut "
    "no-shows 18% for BrightDental in 60 days. Worth a look?\n"
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
