"""Write the midnight pantry recipe card to /output/entry.txt."""

import os

CARD = """MIDNIGHT PEANUT-CHILI NOODLES + CRISPY EGG
Serves 1 | 8 min | 1 pot, 1 small pan
INGREDIENTS: 85g instant noodles (or 90g spaghetti); 1 egg; 1/2 cup frozen peas; 1 tsp oil
SAUCE: 2 tbsp peanut butter, 1 tbsp soy sauce, 2 tsp rice vinegar (or lemon juice), 1 tsp sugar, 1-2 tsp chili crisp, 1/4 tsp garlic powder, 1/4 tsp black pepper
METHOD
1. Boil 750ml water. Whisk sauce in your bowl.
2. Cook noodles 1 min less than packet says, peas in for last 60 sec. Save 120ml cooking water; drain.
3. Meanwhile fry egg in oil, medium-high, 2-3 min: white set, edges crisp, yolk runny.
4. Whisk 3 tbsp hot cooking water into sauce until glossy. Add noodles/peas, toss 30 sec. Clumping? Add water 1 tbsp at a time - sauce should coat in ribbons, not pool.
5. Top with egg + extra chili crisp. Break yolk through noodles.
PRO TIP: Never boil peanut sauce - it turns grainy and splits. Hot starchy noodle water whisked in off-heat makes it silky.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CARD)


if __name__ == "__main__":
    main()
