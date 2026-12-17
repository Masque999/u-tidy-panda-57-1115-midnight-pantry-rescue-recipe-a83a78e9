# Midnight Chickpea Aglio e Olio

A midnight pantry rescue recipe card: crisp chickpeas, garlic, chilli
and toasted breadcrumbs over spaghetti, built only from cupboard staples.

`main.py` writes the 939-character recipe card to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`),
then reads it back and checks its length. The output is deterministic.

Run it with:

```sh
python3 -P -s main.py
```
