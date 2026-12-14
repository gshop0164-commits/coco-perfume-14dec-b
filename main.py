import os

ENTRY = """Pocket Mademoiselle — alcohol-free rollerball (10 ml)
You need: 10 ml roller bottle, 9 ml jojoba or fractionated coconut oil, oils below. No alcohol: it hugs skin instead of projecting.
Base: 3 drops patchouli, 1 vetiver, 3 vanilla, 4 white musk.
Heart: 4 drops May rose (rose oil), 3 jasmine, 2 lychee fragrance oil.
Top: 5 drops Sicilian (sweet) orange, 4 bergamot.
1. Drip the oils into the roller bottle base, heart, then top.
2. Top up with the carrier oil, leaving a fingernail of space; press the roller ball in.
3. Roll between your palms 1 minute to blend. Use it straight away — oils need no maceration; it deepens over 2 days.
4. Swipe wrists and neck; patch-test first.
Twist: warm skin melts the musk-vanilla base while orange, bergamot, rose, jasmine and lychee bloom on top."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
