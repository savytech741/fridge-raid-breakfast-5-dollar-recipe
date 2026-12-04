#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe Contest.

Prints the recipe and writes it to entry.txt (MAKEFUN_OUTPUT_DIR/entry.txt
when set, ./entry.txt otherwise) so the judge can compare entries by file.
"""

import os

RECIPE = """THE DORM-RAID POWER SCRAMBLE
A 10-minute, high-protein breakfast from a basic student fridge
Cost: about $2 a serving  |  Protein: about 40 g per serving  |  Serves 1

INGREDIENTS
- 2 large eggs
- 150 g plain Greek yogurt (about 2/3 cup)
- 40 g rolled oats (about 1/2 cup)
- 1 slice wholemeal bread
- 30 g grated cheddar (a small handful)
- 1 big handful frozen spinach (about 60 g)
- 1 tsp butter or oil
- Salt, black pepper and a pinch of chilli flakes

METHOD
1. Crack the eggs into a mug or bowl. Stir in 2 tablespoons of the yogurt,
   a pinch of salt and plenty of black pepper, and beat until streaky.
2. Melt the butter in a small frying pan over medium heat. Tip in the frozen
   spinach and cook for 1 minute, stirring, until it thaws and any water
   has bubbled away.
3. Pour in the beaten eggs and scatter the oats over the top. Stir slowly
   with a spatula, scraping the pan, for about 2 minutes until the eggs are
   just set in soft, creamy folds. The oats swell in the egg and turn the
   scramble thick and filling.
4. Take the pan off the heat and fold in the cheddar so it melts into the
   hot eggs. Taste and add more salt or pepper if it needs it.
5. Toast the bread while the eggs cook. Pile the scramble on the toast and
   spoon the remaining yogurt alongside, with chilli flakes on top.

WHY IT WORKS
- Eggs + Greek yogurt + cheddar + oats + bread add up to about 40 g of
  protein, enough to stay full through a morning of lectures.
- Everything comes from a basic fridge and freezer: no shopping trip, no
  fancy equipment, one pan and one mug to wash.
- The oats are the trick: stirred into the eggs they make a small scramble
  eat like a big breakfast, for pennies.
- No spinach? Frozen peas work the same way, and a sliced spring onion
  stirred in at the end wakes the whole plate up.
- Make it in a mug in the microwave if you have no hob: 90 seconds, stir,
  60 seconds more, then fold in the cheese.
"""

def main():
    print(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"[saved to {out_path}]")

if __name__ == "__main__":
    main()
