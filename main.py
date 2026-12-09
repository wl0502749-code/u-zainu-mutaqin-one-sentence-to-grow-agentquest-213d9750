#!/usr/bin/env python3
"""Write one sentence proposing a way to grow AgentQuest."""

import os
from pathlib import Path

SENTENCE = (
    "Add a duo badge to profiles: minting the first half sends a friend an "
    "invite to mint the matching half, and the badge completes only after "
    "both check in on the same seven days, so every mint recruits a "
    "partner who pulls both back daily."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(SENTENCE + "\n", encoding="utf-8")
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
