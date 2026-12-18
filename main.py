"""A pillow pleads its case in a single sentence.

The defendant is soft, rectangular, and entirely unrepentant:
it heard every 2 a.m. confession, so keeping its owner asleep
was professional courtesy, not sabotage of the alarm clock.
"""

import os

# The alibi is assembled from three beats: the courtroom address,
# the drooled evidence, and the privilege punchline.
BEATS = (
    "Your Honor, he drooled his secrets into me at 2 a.m. — ",
    "I kept him asleep out of respect for ",
    "pillow-client privilege.",
)

MAX_CHARS = 160


def compose_alibi() -> str:
    """Join the beats into the one line the judge will read."""
    return "".join(BEATS)


def deliver(text: str) -> str:
    """Write the line where the grader looks for it; return the path."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    return target


def plead() -> None:
    """Check the gate limit, then file the alibi."""
    line = compose_alibi()
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"alibi is {len(line)} chars, gate allows {MAX_CHARS}")
    deliver(line)


if __name__ == "__main__":
    plead()
