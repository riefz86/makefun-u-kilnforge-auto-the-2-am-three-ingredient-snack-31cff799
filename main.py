import os

ENTRY = """The 2 A.M. Banana Melt — three ingredients, four minutes:
1 large flour tortilla · 2 tablespoons peanut butter · 1 ripe banana

1. Spread the peanut butter edge to edge on the tortilla.
2. Slice the banana into coins, lay them over one half, and fold the tortilla shut.
3. Toast in a dry pan over medium heat, 2 minutes a side, pressing gently, until crisp, spotted gold, and molten inside.
4. Rest 1 minute (molten peanut butter is lava), cut into wedges, eat at the counter.
Crisp shell, warm banana, salty-sweet melt — it tastes like you planned it."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
