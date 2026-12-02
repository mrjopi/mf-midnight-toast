import os

ENTRY = (
    "Midnight shoyu-honey butter toast. One thick slice of white bread, "
    "toasted 2 minutes until the edges just turn gold. Mix 1 tbsp salted "
    "butter, 1 tsp soy sauce and 1 tsp honey into a glossy paste and spread "
    "it edge to edge. Grill 90 seconds more: the glaze bubbles, the edges "
    "turn deep amber, and the kitchen smells like salted caramel. Pull it "
    "the second it smells like caramel \u2014 ten seconds more and it burns. "
    "Shower with 1 tsp toasted sesame seeds and eat it standing up, while "
    "the glaze is still crackling."
)


def check_entry():
    """Self-check gate: entry must be 1-600 UTF-8 chars, not blank,
    and the file on disk must match ENTRY exactly."""
    with open("/output/entry.txt", encoding="utf-8") as f:
        text = f.read()
    assert text == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(text) <= 600, f"entry length {len(text)} outside 1-600"
    assert text.strip(), "entry is blank"
    print(f"ok: gate passed ({len(text)} chars, UTF-8, matches ENTRY)")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"ok: entry.txt written and verified ({len(ENTRY)} chars)")
    check_entry()


if __name__ == "__main__":
    main()
