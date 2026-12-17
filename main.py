import os

CARD = """MIDNIGHT CHICKPEA AGLIO E OLIO (1 cook, 15 min)
Crisp chickpeas, garlic, chilli, crunch.

INGREDIENTS: 100 g spaghetti; 1 tsp salt; 120 g tinned chickpeas
(1/2 tin), drained, dry; 3 tbsp olive oil (2+1); 2 garlic cloves
sliced; 1/2 tsp chilli flakes; 1/2 tsp smoked paprika; 1/4 tsp
pepper; 2 tbsp breadcrumbs; 1 tbsp lemon juice or vinegar.

METHOD
1. Boil pasta in salted water, 1 min shy of packet.
   Save 150 ml pasta water; drain.
2. Meanwhile fry chickpeas in 2 tbsp oil, medium-high,
   5-6 min, shaking once, till golden-crisp.
3. Lower heat: add 1 tbsp oil, garlic, chilli, paprika.
   Sizzle 30 sec, fragrant, not brown.
4. Add pasta + 100 ml pasta water; toss 1 min on medium
   till glossy, splashing in more if dry.
5. Off heat add lemon and pepper; toss, taste for salt.
6. Toast breadcrumbs 1 min in hot pan; scatter over.

PRO TIP: Roll chickpeas dry in a towel first - dry crisp,
wet steam. Salt last to keep the crunch.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CARD)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == CARD
    assert 600 <= len(back) <= 950, len(back)

if __name__ == "__main__":
    main()
