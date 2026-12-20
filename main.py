#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — entry for make.fun.

Writes one sentence (<=180 characters) naming the single best upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.

Candidates considered (deliciousness, then practicality, then vividness):
- Chili crisp folded through: crunchy garlic, Sichuan tingle, ruby oil.
  Vivid, but it only tops the bowl; the thin broth stays thin.
- Egg-yolk emulsion, carbonara-style: silky and rich, but fiddly —
  one degree too hot and it scrambles.
- Brown butter blooming the seasoning: nutty and chef-like, but the
  transformation is mostly aroma.
- Japanese mayo whisked into the hot broth: one cheap spoonful, no
  extra cooking, and it emulsifies the whole broth into a milky,
  tonkotsu-style soup. The entire bowl changes, not just the surface,
  and any home cook can do it tonight. Winner.
"""

import os

SENTENCE = (
    "Whisk a spoonful of Japanese mayo into the steaming broth until it "
    "turns milky, tangy and tonkotsu-rich, coating every springy noodle "
    "in silky, savory cream worth slurping dry."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 180, len(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
