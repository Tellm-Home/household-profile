# Writes docs/pictures-and-icons.md from the rule tables in generator/icons.py, so the two never drift.
# Run after changing icons.py:  python3 generator/tools/make_icon_doc.py
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "generator"))
import icons


def words(p):
    for x in ("\\b", "?", "(", ")"):
        p = p.replace(x, "")
    return ", ".join(p.split("|"))


rows = "\n".join("| `%s` | %s |" % (k, v) for k, v in icons.ICON_MEANING.items())
dish_icons = "\n".join("| %s | `%s` |" % (words(p), i) for p, i in icons.DISH_ICON)
dish_pics = "\n".join("| %s | %s |" % (d, ", ".join(fs)) for d, fs in icons.DISH_PICTURE)
protein = "\n".join("| %s | `%s` |" % (words(p), i) for p, i in icons.PROTEIN_ICON)
context = "\n".join("| %s | `%s` |" % (words(p), i) for p, i in icons.MEAL_CONTEXT_ICON)
never = ", ".join(sorted(icons.DECORATIVE))
doc = f'''# Pictures and icons

**One rule: a picture or icon must show the thing its line names. Without a picture, an icon for that kind of food; if nothing fits, show nothing.** A generic stand-in, like a spice box, a star or a plain "food" icon, tells the household nothing and makes the profile look templated, so the generator never adds one.

The rules live in [generator/icons.py](../generator/icons.py). The build follows them, and `check.py` refuses icons that break them. This page is generated from that file by `generator/tools/make_icon_doc.py`.

## Pictures on cards

- **Meals, notes, proteins and shelves** show the picture of what their text names, the first thing named first, at most two. "Chicken, prawns or fish" shows chicken, "Roti with dal" shows roti, and "Ordered in or eaten out" shows the delivery bag. Every picture and the words it answers to are in [library/ingredients.md](../library/ingredients.md). That covers ingredients, cooked dishes, meal moments such as tiffins and meal-prep boxes, drinks, kitchen equipment and shopping.
- **A few dishes borrow an ingredient picture** because that ingredient is what you see on the plate:

| Dish | Picture |
|---|---|
{dish_pics}

- **A card that names nothing with a picture** shows an icon for what the meal is about, or no picture at all:

| Words on the card | Icon |
|---|---|
{context}

- **A card or protein whose food has no picture yet** shows an icon for what kind of food it is, never a picture of another food. Proteins use this table, first match wins; if nothing matches, the space stays empty:

| Words in the protein | Icon |
|---|---|
{protein}

- **`art` in a household file** is only for choosing between things the card already names. The build flags `art` for something the card doesn't mention.

## Icons on dish and cuisine chips

A chip gets an icon only when one shows that dish. Everything else is a plain text chip.

| Words in the dish | Icon |
|---|---|
{dish_icons}

Cuisines get an icon only when one food stands for the whole cuisine: chopsticks for East Asian cuisines, pizza for Italian. Regional Indian cuisines get none. The cuisine tiles in "Food you love" show icons only if every tile has one, so the grid stays even.

## Icons in the household file

People's "noticed" lines and the rules tiles take an `icon` only when one of these means exactly what the line is about. Otherwise leave `icon` out; the line reads fine without one.

| Icon | Use it only for |
|---|---|
{rows}

**Never use:** {never}. They're decorative and say nothing about the line, so the check stops the build if one is used.

Examples:
- travel 6 days a month: `airplane`
- washing up: `dishwasher`
- "Up around noon": `sleep`
- "Cutting down on potato": no icon
'''
open(os.path.join(ROOT, "docs", "pictures-and-icons.md"), "w").write(doc)
print("wrote docs/pictures-and-icons.md")
