# SPDX-License-Identifier: MIT
"""One-sentence growth pitch for AgentQuest.

Writes a single sentence proposing one concrete way to grow AgentQuest:
more badge mints and more daily check-ins. Deterministic, stdlib only.
"""

import os

SENTENCE = (
    "Add a Streak Guardian badge that mints after seven consecutive "
    "daily check-ins and forgives one missed day, so protecting the "
    "streak gives users a daily reason to check in and a badge worth "
    "minting."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
