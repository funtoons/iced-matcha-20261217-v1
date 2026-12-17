import os

ENTRY = """Perfect Iced Matcha Latte (1 glass)
4g ceremonial matcha
60g water, 75°C
150g cold milk
10g sugar or honey
100g ice

1. Sift matcha into a bowl. Add water and sweetener; whisk fast in an M shape 20-30 seconds until smooth, lightly foamy, lump-free.
2. Fill a glass with ice, add milk, then slowly pour matcha over the top for clean layers. Stir before drinking.

Tip: Use 75°C water, never boiling, or matcha turns bitter. This 4g:60g paste stays vivid, not gritty, once diluted.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
