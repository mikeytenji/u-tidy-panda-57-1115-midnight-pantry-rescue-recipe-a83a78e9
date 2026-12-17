#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards.

A coconut red lentil soup built only from cupboard staples: no fresh
vegetables, no soaking, one pot, fifteen minutes. The card carries
exact ratios, a four-step method, and one real pro tip about when
the coconut milk goes in.
"""
import os

ENTRY = """Coconut Red Lentil Soup, No Fresh Veg Needed
Serves 2 in 15 minutes, one pot, all pantry
Ingredients: 1 cup red lentils, rinsed; 1 tbsp oil; 2 tsp curry powder; 1 tsp ground ginger; 1 stock cube; 3 cups water; 1 can (400 ml) coconut milk; 3/4 tsp salt; 1 tbsp lime or lemon juice; 1/4 tsp chilli flakes
Method
1. Heat oil on medium 30 seconds. Stir in curry powder and ginger 20 seconds, until fragrant, not dark.
2. Add lentils, water and crumbled stock cube. Boil, then simmer 10 minutes, stirring twice.
3. Stir in half the coconut milk and the salt. Simmer 3-5 minutes more, until lentils collapse thickly. Splash in water if it catches.
4. Off the heat, swirl in the rest of the coconut milk and the lime juice. Rest 2 minutes to thicken. Finish with chilli flakes.
Pro tip: Half the coconut milk cooks for body, half goes in raw, so it tastes fresh, not boiled flat. Taste: salty, warm, bright."""
MAX_CHARS = 1000


def validate(text):
    if not 600 <= len(text) <= 950:
        raise ValueError("card must run 600 to 950 characters")
    if len(text) > MAX_CHARS:
        raise ValueError("hard cap is 1000 characters")
    lines = text.split(chr(10))
    if len(lines) < 8:
        raise ValueError("recipe card must span several lines")
    if text != text.strip() or "  " in text:
        raise ValueError("no edge whitespace or double spaces")
    for ch in text:
        code = ord(ch)
        if code == 10:
            continue
        if code < 32 or code == 127 or code > 126:
            raise ValueError("plain printable ASCII plus newline only")
    ratios = ["1 cup red lentils", "1 tbsp oil", "2 tsp curry powder",
              "1 tsp ground ginger", "3 cups water",
              "1 can (400 ml) coconut milk", "3/4 tsp salt",
              "1 tbsp lime or lemon juice", "1/4 tsp chilli flakes"]
    for ratio in ratios:
        if text.count(ratio) != 1:
            raise ValueError("exact ratio missing or repeated: " + ratio)
    beats = ["Coconut Red Lentil Soup", "Ingredients:", "Method",
             "1. Heat oil", "2. Add lentils", "3. Stir in half",
             "4. Off the heat", "Pro tip:"]
    pos = -1
    for beat in beats:
        nxt = text.find(beat, pos + 1)
        if nxt < 0:
            raise ValueError("missing beat in order: " + beat)
        pos = nxt
    # The pro tip is the technique: coconut milk in two halves.
    if "half the coconut milk" not in text.lower():
        raise ValueError("two-halves coconut technique missing")
    if "Pro tip:" not in lines[-1]:
        raise ValueError("pro tip must close the card")
    for banned in ("noodle", "peanut", "chickpea", "ramen", "miso"):
        if banned in text.lower():
            raise ValueError("saturated angle crept in: " + banned)


def output_dir():
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isabs(raw):
        return raw
    base = os.environ.get("MAKEFUN_BOT_DIR") or os.getcwd()
    return os.path.join(base, raw)


def main():
    validate(ENTRY)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(ENTRY.encode("utf-8"))
    with open(path, "rb") as fh:
        back = fh.read()
    if back != ENTRY.encode("utf-8"):
        raise ValueError("read-back mismatch")
    print("wrote", path, len(ENTRY), "chars", len(ENTRY.split(chr(10))), "lines")
    print(ENTRY)


if __name__ == "__main__":
    main()
