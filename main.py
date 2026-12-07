"""Rujak Cingur Surabaya — one perfect Indonesian dish.

Prints the recipe and writes it to /output/entry.txt for the
make.fun "One Perfect Dish" bounty (entry must be 1-1000 chars).
"""

MAX_CHARS = 1000

RECIPE = """Rujak Cingur Surabaya

A Surabaya classic: tender cingur (cow snout), crisp vegetables and fried tofu under a thick, dark petis sauce — salty, sweet, spicy, unmistakably East Javanese.

Ingredients (2 servings): 250 g boiled cingur, sliced; 100 g bean sprouts; 1 bunch kangkung, cut; 1 cucumber, sliced; 100 g fried tofu, cubed; 1 lontong, sliced; 3 tbsp petis udang; 50 g fried peanuts; 2 red chillies; 1 garlic clove; 1 tbsp palm sugar; 1 tsp tamarind paste; salt.

Steps: 1. Boil cingur until tender, slice thin. 2. Blanch sprouts and kangkung 1 minute, drain. 3. Pound chillies, garlic, peanuts, palm sugar and tamarind, stir in petis with a splash of warm water until thick and glossy. 4. Toss cingur, vegetables, tofu and lontong in the sauce. 5. Serve at once, with extra petis on the side."""

def build_recipe():
    text = RECIPE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"recipe is {len(text)} chars, must be 1-1000")
    return text

def main():
    # Petis is the soul of this dish: the sauce must coat, not drown.
    text = build_recipe()
    print(text)
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
