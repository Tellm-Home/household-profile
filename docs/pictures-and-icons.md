# Pictures and icons

**One rule: a picture or icon must show the thing its line names. Without a picture, an icon for that kind of food; if nothing fits, show nothing.** A generic stand-in, like a spice box, a star or a plain "food" icon, tells the household nothing and makes the profile look templated, so the generator never adds one.

The rules live in [generator/icons.py](../generator/icons.py). The build follows them, and `check.py` refuses icons that break them. This page is generated from that file by `generator/tools/make_icon_doc.py`.

## Pictures on cards

- **Meals, notes, proteins and shelves** show the picture of what their text names, the first thing named first, at most two. "Chicken, prawns or fish" shows chicken, "Roti with dal" shows roti, and "Ordered in or eaten out" shows the delivery bag. Every picture and the words it answers to are in [library/ingredients.md](../library/ingredients.md). That covers ingredients, cooked dishes, meal moments such as tiffins and meal-prep boxes, drinks, kitchen equipment and shopping.
- **A few dishes borrow an ingredient picture** because that ingredient is what you see on the plate:

| Dish | Picture |
|---|---|
| salad | cucumber, tomato-fresh |
| cut salad | cucumber, tomato-fresh |
| vegetables | tomato-fresh, spinach |
| veggies | tomato-fresh, spinach |
| khichdi | rice |
| fried rice | rice |
| jeera rice | rice |
| cut fruit | banana, orange |
| fruit | banana |

- **A card that names nothing with a picture** shows an icon for what the meal is about, or no picture at all:

| Words on the card | Icon |
|---|---|
| tiffin, lunch box, school | `backpack` |
| boxes, meal prep, container | `box` |
| office, canteen, work | `briefcase` |
| out, restaurant, eating out | `building_shop` |
| weekend, saturday, sunday | `calendar_ltr` |
| guest | `guest` |
| travel | `airplane` |
| breakfast, morning | `weather_sunny` |
| dinner, night, evening | `weather_moon` |
| snack | `cookies` |
| gym, workout, post-workout, pre-workout | `dumbbell` |
| birthday, festival, celebrat, party | `gift` |
| grocer | `shopping_bag` |
| juice | `drink_to_go` |

- **A card or protein whose food has no picture yet** shows an icon for what kind of food it is, never a picture of another food. Proteins use this table, first match wins; if nothing matches, the space stays empty:

| Words in the protein | Icon |
|---|---|
| eggs, omelet, omelette, bhurji, anda | `food_egg` |
| chicken, mutton, keema, kheema, meat, lamb, goat, beef, pork, liver, offal, kaleji, duck, turkey | `food_chicken_leg` |
| fish, prawn, shrimp, seer, surmai, mackerel, bangda, sardine, pomfret, crab, squid, rohu, hilsa | `food_fish` |
| protein powder, whey, protein shake, protein bar | `dumbbell` |
| paneer, tofu, soya, soy, tempeh, seitan, rajma, chana, chole, chickpea, dal, lentil, sprout, beans, moong, urad, masoor, peanut, nuts, almond, cheese, curd, yoghurt, dahi, mushroom, milk | `leaf_one` |

- **`art` in a household file** is only for choosing between things the card already names. The build flags `art` for something the card doesn't mention.

## Icons on dish and cuisine chips

A chip gets an icon only when one shows that dish. Everything else is a plain text chip.

| Words in the dish | Icon |
|---|---|
| eggs, omelet, omelette, bhurji, anda | `food_egg` |
| chicken, mutton, keema, kheema, meat, lamb, goat, beef, pork, liver, offal, kaleji, duck, turkey | `food_chicken_leg` |
| fish, prawn, shrimp, seer, surmai, mackerel, bangda, sardine, pomfret, crab, squid, rohu, hilsa | `food_fish` |
| salad | `bowl_salad` |
| noodle, chow mein, hakka, maggi, ramen, thukpa | `bowl_chopsticks` |
| rice, biryani, pulao, pulav, khichdi, poha | `food_grains` |
| bread, toast, sandwich, pav, buns | `food_toast` |
| pizza | `food_pizza` |
| cake, dessert, kheer, halwa, payasam, ladoo, laddu, jamun, mithai | `food_cake` |
| coffee, tea, chai | `drink_coffee` |
| fruit, apple, banana, mango, papaya, orange, grapes, guava | `food_apple` |
| carrot | `food_carrot` |
| biscuit, cookie | `cookies` |

Cuisines get an icon only when one food stands for the whole cuisine: chopsticks for East Asian cuisines, pizza for Italian. Regional Indian cuisines get none. The cuisine tiles in "Food you love" show icons only if every tile has one, so the grid stays even.

## Icons in the household file

People's "noticed" lines and the rules tiles take an `icon` only when one of these means exactly what the line is about. Otherwise leave `icon` out; the line reads fine without one.

| Icon | Use it only for |
|---|---|
| `weather_sunny` | mornings, breakfast |
| `weather_moon` | evenings, dinner, nights |
| `sleep` | sleeping in, waking up late |
| `bed` | rest, a lie-in |
| `clock` | a time of day, how long something takes |
| `clock_alarm` | a fixed time or deadline |
| `timer` | a duration, cooking time |
| `calendar_ltr` | days, dates, how often, how long something keeps |
| `calendar_clock` | a schedule, a day and time |
| `arrow_sync` | leftovers reused, something repeated |
| `arrow_shuffle` | variety, rotation, never the same |
| `airplane` | travel, being away |
| `briefcase` | work, office |
| `backpack` | school, tiffin |
| `guest` | guests, visitors |
| `people` | the whole family, everyone at home |
| `person` | one person |
| `home` | at home, kept at home |
| `key` | keys, access to the house |
| `stove` | cooking on the hob, the stove |
| `oven` | the oven, baking, the microwave |
| `spatula_spoon` | cooking tools, cookware |
| `dishwasher` | washing up, dishes |
| `drop` | water, washing, cleaning |
| `temperature` | the fridge, hot or cold |
| `fire` | spice, heat |
| `warning` | an allergy or a health caution |
| `prohibited` | never, not allowed |
| `cart` | shopping, the cart |
| `building_shop` | a shop, eating out |
| `receipt` | bills, prices, budget |
| `vehicle_truck_profile` | deliveries |
| `box` | packed goods, storage |
| `leaf_one` | vegetarian |
| `leaf_two` | vegetables, greens |
| `leaf_three` | herbs |
| `note` | a written note |
| `chat` | messages, telling us |
| `food_egg` | eggs |
| `food_chicken_leg` | chicken or meat |
| `food_fish` | fish or seafood |
| `food_carrot` | carrots |
| `food_apple` | fruit |
| `food_grains` | rice, grains, poha |
| `food_toast` | bread, toast, sandwiches |
| `food_pizza` | pizza, Italian |
| `food_cake` | sweets, desserts |
| `bowl_salad` | salad |
| `bowl_chopsticks` | noodles, Chinese and other East Asian food |
| `cookies` | biscuits, cookies |
| `drink_coffee` | coffee, tea |
| `drink_to_go` | a drink taken out, juice |
| `drink_bottle` | a bottle, juice or milk in bottles |
| `drink_wine` | wine, drinks with dinner |
| `drink_beer` | beer |
| `water` | drinking water, a water can |
| `shopping_bag` | groceries, a grocery run |
| `vehicle_truck_bag` | grocery delivery |
| `gas_propane` | the gas cylinder |
| `archive` | the pantry, stored staples |
| `bin_recycle` | waste, recycling, compost |
| `earth_leaf` | organic, natural produce |
| `dumbbell` | the gym, fitness, protein goals |
| `run` | exercise, a run, a walk |
| `heart_pulse` | health, a diet for health |
| `pill` | supplements, medicines |
| `scales` | weight, portion size |
| `gift` | birthdays, festivals, celebrations |
| `animal_paw_print` | pets, pet food |

**Never use:** food, heart, sparkle, star. They're decorative and say nothing about the line, so the check stops the build if one is used.

Examples:
- travel 6 days a month: `airplane`
- washing up: `dishwasher`
- "Up around noon": `sleep`
- "Cutting down on potato": no icon
