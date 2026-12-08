#!/usr/bin/env python3
"""GPS one-liner entry: one calm spoken line from a totally lost navigator.

Candidates drafted and judged against the bounty criteria
(1 = a line a GPS would really say when lost,
 2 = calm real navigation-unit voice, one spoken line,
 3 = laugh from being lost + cheerful machine confidence,
 4 = punchline lands on first read,
 5 = fresh idea, not the stale "recalculating" joke):

  A. "In 200 meters, turn left onto a road that does not appear on any map, including mine."
     Strong lost-map image, but the punchline arrives late and flat.
  B. "Continue for 5 kilometers. By then, one of us should recognize something."
     Warm shared-lostness, but the confidence is too wobbly for a nav unit.
  C. "You have arrived at a location I will be naming shortly."
     Clean arrival gag, but a GPS announcing arrival is a familiar joke shape.
  D. "Head east for 3 kilometers. If we see the ocean, we went too far east."
     Visual, but it only works near a coast and reads like a riddle.
  E. "Take the next exit. I want to see where it goes too."
     Cute, but too casual — a real unit would never sound this curious.

Revision: candidate A had the right situation but buried its joke in a
long tail ("does not appear on any map, including mine"). The final line
keeps A's lost-map premise and rebuilds it as two spoken beats — a calm,
ordinary instruction, then a short contrast that lands instantly:
the map ends, the confidence does not. That contrast is the cheerful
machine certainty the bounty rewards, it is said exactly the way a real
unit talks, and it avoids the recalculating/rerouting cliche entirely.
"""

import os

JOKE = "In 300 meters, turn left. My map ends here, but my confidence doesn't."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(JOKE + "\n")


if __name__ == "__main__":
    main()
