---
name: household-profile
description: Make or update an M household profile (the HTML page and PDF sent to a household after the home visit) from visit notes, a call transcript, a filled form or a voice-note transcript. Use when someone says "make a household profile", "new house", "profile for <names>", pastes visit notes, or asks to change something in an existing profile.
---

# Make a household profile

You turn what the team learned on a home visit into `profiles/<house>/household.json`, then build the page and PDF with one command. The person you're helping is usually not technical. Talk in plain words, never show them JSON unless they ask, and do the file work yourself.

## 1. Get the notes

First, quietly get the latest pictures and fixes by running `git pull` in the project folder. Skip it if there's no internet, and never discard local changes without asking.

- If they pasted notes, attached a file or named one, use that. If not, ask them to paste the visit notes or a transcript. That's the only thing you need to start.
- Updating an existing house: open `profiles/<house>/household.json`, make the change they asked for, and skip to step 5.

## 2. Ask what the notes don't settle

Before drafting anything, read the notes and ask the person the questions that matter most. Send one short numbered message in plain words, naming each person in the house. Always cover these four:

1. **Allergies and intolerances, for every person.**
   - If the notes mention one, confirm the detail that changes cooking. For example: "Bilal's peanut allergy: is peanut oil also out?"
   - If the notes say nothing about someone, ask. Never assume they have none.
2. **No-gos.** List the no-gos you found, then ask what else the household never wants cooked, served or bought. That covers ingredients, dishes, brands, apps and cookware.
3. **How often they eat each protein**, for any protein the conversation doesn't already settle. For example: "Chicken: most days, or once or twice a week?"
4. **Anything else important that the notes don't answer.** For example: health diets (diabetes, low salt, low oil), fasting or religious days, children's food, fixed meal times, guests, and kitchen equipment that's off limits.

Add at most two more questions for other real gaps, such as what goes in a tiffin. Keep it to one message, not a questionnaire, and wait for the answers.

Then:
- Save their notes as `profiles/<slug>/notes.md`. The slug comes from the names, e.g. `asha-bilal`.
- Add their answers under a heading "Confirmed with the teammate on <date>".
- If they don't know an answer, leave that field out. The build keeps listing it under "Confirm with the teammate before sending", and the profile isn't ready until everyone's allergies are confirmed.

## 3. Draft the household file

Read these every time:
- [docs/household-file.md](../../../docs/household-file.md), the spec
- [docs/pictures-and-icons.md](../../../docs/pictures-and-icons.md), which pictures and icons may be used

Look at [examples/four-people/household.json](../../../examples/four-people/household.json) for a complete file, then write `profiles/<slug>/household.json`.

Rules that matter more than anything else:

- **Only what the notes and answers say.** Never invent a dish, an app, a rule, an allergy or a number to fill a section. If they don't cover something, leave that field or section out. Leaving something out is always better than guessing.
- **Nothing about who orders or who decides the menu.**
- **Rules are the household's preferences**, written about them ("Ask before throwing anything out"), never about M staff or what M does.
- **Allergies are only real allergies or intolerances, and only once confirmed.** Write "No allergies" only when that was confirmed. Dislikes and avoids go in no-gos ("Peanuts", "An avoid, not an allergy").
- **Icons and pictures only when they show what the line is about.**
  - Give a "noticed" line or a rule tile an `icon` only if one in the guide means exactly that ("airplane" for travel, "dishwasher" for washing up). Otherwise leave `icon` out.
  - Never use star, heart, sparkle or food.
  - Don't set `art` unless the card names that food. Pictures are picked from the words automatically.
- House voice: short, calm, sentence case, no exclamation marks, no emoji, and Indian food names as the household says them.
- Don't set `avatar`, `title`, `greeting` or the standard headings; they're filled in. Set them only if the person asks.
- **Proteins:** every protein gets a frequency, using the `freq` and `label` steps in the guide (4 Every day, 3 Day to day, 2 Often or Once in a while, 1 Occasionally), so every profile reads the same. Work it out from what was said in the conversation ("eggs every morning" is 4, "fish on Sundays" is 2). If nothing in the conversation says how often, ask in the questions before drafting; never guess.
- **Spice:** only if the notes say. "Spicy" is 3, "normal" or "medium" is 2, "mild" or "not spicy" is 1. Otherwise leave `spice` out.
- **Something only one person avoids** goes on their card as an "Avoids" line in `noticed` ("Mushrooms"), not in the house no-gos.
- **A real allergy** goes in `allergies` ("Peanut allergy"), which becomes the red chip; what to watch for goes in `allergy_detail` ("Peanuts, including oil"), only if the visit said it. "No allergies" shows no chip.

## 4. Check it with the person before building

Show a short plain-language summary, not the JSON:

- who lives there (names, diet, allergies)
- cuisines, apps, meals, the top proteins, spice level
- the rules and no-gos
- **Left out:** anything you weren't sure about, each with the question that would settle it

Ask them to confirm or correct, wait for their answer, and apply their corrections.

## 5. Build

```bash
python3 generator/make.py <slug>
```

It checks the file, builds the page, checks every line fits on a phone, and makes the PDF in about 15 seconds. It also writes scratch files in `generator/tools/.tmp/`; that's normal. Read its output:

- **"Confirm with the teammate before sending"**: ask the person exactly those points, add the answers to the file and to `notes.md`, then build again. Don't fill these in yourself.
- **"The household file needs fixing"**: fix those fields yourself and run it again. A decorative or unknown icon is fixed by choosing one from the icon guide that shows what the line is about, or by removing it.
- **"Text that doesn't fit"**: shorten that text, keeping the meaning and the household's own words where you can, and run again.
  - "Too many apps on the … shelf" means more than 3 apps on one shelf. Keep the 3 they use most for that shelf and ask the person if that's right.
- **"Pictures that don't match their card"**: remove that `art`, or name the food in the card's text if it really belongs there.
- **"No picture yet"**: not a blocker; that item shows no picture. Tell the person which picture is missing so they can ask the designer. If the item has a close match in [library/ingredients.md](../../../library/ingredients.md) under another name, use that name instead.
- **"These cards name no food"**: fine. The card shows text only, or an icon for what the meal is about.
- **"Shown as a text tile"**: the app has no logo. That's fine and looks intended.
- **"Worth a look"**: fix anything that breaks the writing rules, and mention the rest.

Run it again until it says **Ready to send**.

## 6. Hand it over

Tell them where the files are, as links:

- the PDF: `profiles/<slug>/household-<slug>.pdf` (this is what gets sent)
- the page: `profiles/<slug>/household-<slug>.html`

Offer to show them the page before they send it. Either start the `profiles` preview server (`.claude/launch.json`) and open `http://localhost:8778/profiles/<slug>/household-<slug>.html`, or give them the HTML file to open in Chrome. Mention anything still open, such as missing pictures or unanswered questions.

## Don't

- Don't change the design, the CSS, or anything in `generator/` or `library/` while making a profile. If the person wants a design change, explain that it changes every profile and should go through the designer.
- Don't commit or push `profiles/`. Household files hold names and home details and stay on this computer; `.gitignore` already keeps them out.
- Don't send the PDF anywhere yourself.
