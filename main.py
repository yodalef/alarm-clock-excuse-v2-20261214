"""A small entry program: one tired alarm clock pleads its case."""

import os

# The clock speaks for itself here, in a single breath.
plea = (
    "I rang at 6:30 like I'm paid to; your thumb negotiated nine minutes "
    "at a time, five times, eyes shut. By 7:15 I was the only one awake, "
    "so I clocked out and let your dreams cover the shift."
)

# The gate allows at most two hundred characters, so the plea keeps under it.
ceiling = 200


def deliver() -> None:
    if not plea.strip():
        raise ValueError("the clock has nothing to say")
    if len(plea) > ceiling:
        raise ValueError(f"plea runs to {len(plea)} characters, over {ceiling}")
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(plea + "\n")


if __name__ == "__main__":
    deliver()
