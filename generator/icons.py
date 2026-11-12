# Which pictures and icons a profile may show. The one rule: a picture or icon must show the thing
# its line names. When nothing fits, show nothing; never a generic stand-in.
# build.py picks with these tables, check.py validates icons with them, and
# docs/pictures-and-icons.md explains them for people.
import re

# Icons a household file may name (people's "noticed" lines, rules tiles, a cuisine's own icon),
# each with the only thing it may stand for.
ICON_MEANING = {
    "weather_sunny": "mornings, breakfast",
    "weather_moon": "evenings, dinner, nights",
    "sleep": "sleeping in, waking up late",
    "bed": "rest, a lie-in",
    "clock": "a time of day, how long something takes",
    "clock_alarm": "a fixed time or deadline",
    "timer": "a duration, cooking time",
    "calendar_ltr": "days, dates, how often, how long something keeps",
    "calendar_clock": "a schedule, a day and time",
    "arrow_sync": "leftovers reused, something repeated",
    "arrow_shuffle": "variety, rotation, never the same",
    "airplane": "travel, being away",
    "briefcase": "work, office",
    "backpack": "school, tiffin",
    "guest": "guests, visitors",
    "people": "the whole family, everyone at home",
    "person": "one person",
    "home": "at home, kept at home",
    "key": "keys, access to the house",
    "stove": "cooking on the hob, the stove",
    "oven": "the oven, baking, the microwave",
    "spatula_spoon": "cooking tools, cookware",
    "dishwasher": "washing up, dishes",
    "drop": "water, washing, cleaning",
    "temperature": "the fridge, hot or cold",
    "fire": "spice, heat",
    "warning": "an allergy or a health caution",
    "prohibited": "never, not allowed",
    "cart": "shopping, the cart",
    "building_shop": "a shop, eating out",
    "receipt": "bills, prices, budget",
    "vehicle_truck_profile": "deliveries",
    "box": "packed goods, storage",
    "leaf_one": "vegetarian",
    "leaf_two": "vegetables, greens",
    "leaf_three": "herbs",
    "note": "a written note",
    "chat": "messages, telling us",
    "food_egg": "eggs",
    "food_chicken_leg": "chicken or meat",
    "food_fish": "fish or seafood",
    "food_carrot": "carrots",
    "food_apple": "fruit",
    "food_grains": "rice, grains, poha",
    "food_toast": "bread, toast, sandwiches",
    "food_pizza": "pizza, Italian",
    "food_cake": "sweets, desserts",
    "bowl_salad": "salad",
    "bowl_chopsticks": "noodles, Chinese and other East Asian food",
    "cookies": "biscuits, cookies",
    "drink_coffee": "coffee, tea",
    "drink_to_go": "a drink taken out, juice",
}
# Decorative icons say nothing about the line they sit on, so they are never allowed.
DECORATIVE = {"star", "heart", "sparkle", "food"}

# Dish names -> icon, for the dish chips and cuisine chips. Only dishes an icon really shows;
# dosa, idli, roti, dal, sabzi, paneer, pasta and the like get no icon.
DISH_ICON = [
    (r"\beggs?\b|omelet|omelette|bhurji|\banda\b", "food_egg"),
    (r"chicken|mutton|keema|kheema|\bmeat\b|\blamb\b|\bgoat\b|\bbeef\b|\bpork\b", "food_chicken_leg"),
    (r"fish|prawn|shrimp|\bseer\b|surmai|mackerel|bangda|sardine|pomfret|\bcrab\b|squid|rohu|hilsa", "food_fish"),
    (r"salad", "bowl_salad"),
    (r"noodle|chow ?mein|hakka|maggi|ramen|thukpa", "bowl_chopsticks"),
    (r"\brice\b|biryani|pulao|pulav|khichdi|\bpoha\b", "food_grains"),
    (r"bread|toast|sandwich|\bpav\b|\bbuns?\b", "food_toast"),
    (r"pizza", "food_pizza"),
    (r"cake|dessert|kheer|halwa|payasam|ladoo|laddu|jamun|mithai", "food_cake"),
    (r"coffee|\btea\b|\bchai\b", "drink_coffee"),
    (r"fruit|apple|banana|mango|papaya|orange|grapes|guava", "food_apple"),
    (r"carrot", "food_carrot"),
    (r"biscuit|cookie", "cookies"),
]
# Cuisines with a food that stands for the whole cuisine. Regional Indian cuisines have none.
CUISINE_ICON = [
    (r"chinese|thai|japanese|korean|asian|tibetan|burmese|vietnamese", "bowl_chopsticks"),
    (r"italian", "food_pizza"),
]
# A meal card that names no food can still show what the meal is about.
MEAL_CONTEXT_ICON = [
    (r"tiffin|lunch ?box|school", "backpack"),
    (r"\bbox(es)?\b|meal ?prep|container", "box"),
    (r"office|canteen|\bwork\b", "briefcase"),
    (r"\bout\b|restaurant|eat(ing)? out", "building_shop"),
    (r"weekend|saturday|sunday", "calendar_ltr"),
    (r"guest", "guest"),
    (r"travel", "airplane"),
    (r"breakfast|morning", "weather_sunny"),
    (r"dinner|night|evening", "weather_moon"),
    (r"snack", "cookies"),
]
# Dishes that show an ingredient picture: only where that ingredient is what you see on the plate.
DISH_PICTURE = [
    ("salad", ["cucumber", "tomato-fresh"]), ("cut salad", ["cucumber", "tomato-fresh"]),
    ("vegetables", ["tomato-fresh", "spinach"]), ("veggies", ["tomato-fresh", "spinach"]),
    ("khichdi", ["rice"]), ("fried rice", ["rice"]), ("jeera rice", ["rice"]),
    ("cut fruit", ["banana", "orange"]), ("fruit", ["banana"]),
]


def first(table, text):
    """The icon whose pattern appears earliest in the text, or None."""
    t = (text or "").lower()
    hits = [(m.start(), icon) for pat, icon in table if (m := re.search(pat, t))]
    return min(hits)[1] if hits else None
