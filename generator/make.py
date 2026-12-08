#!/usr/bin/env python3
"""Make a household profile in one step: check the household file, build the page, check that every
line fits, then make the PDF.

usage:
  python3 generator/make.py profiles/<house>/household.json
  python3 generator/make.py <house>                 (same thing, using the folder name)
  python3 generator/make.py <house> --no-pdf        (page only, faster while editing)
  python3 generator/make.py <house> --contrast      (also list text that fails the contrast check)
"""
import json, os, re, subprocess, sys

GEN = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(GEN)
TOOLS = os.path.join(GEN, "tools")
CHROMES = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
           os.path.expanduser("~/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")]
# lines that fail contrast on purpose or are waiting on a design decision (see CLAUDE.md)
KNOWN_CONTRAST = ("[k] About your household", "[tag] Household Profile", "[chip o", "[fp]", "[SPAN]")


def find_file(arg):
    for p in (arg, os.path.join(arg, "household.json"), os.path.join(ROOT, "profiles", arg, "household.json")):
        if os.path.isfile(p):
            return os.path.abspath(p)
    sys.exit(f"Can't find a household file for “{arg}”. Expected profiles/{arg}/household.json")


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


PAGE_MAX = 1400   # px at 390 wide: about one and a half phone screens per PDF page


def page_breaks(cuts, height):
    """Where the PDF starts each page. Cuts only fall between sections or between cards ("s" or "c" from
    measure.py). A page ends at a section boundary when that fills at least half of it, else at the last
    card gap that fits; a section or card taller than a page gets a page of its own."""
    ys, y = [0], 0
    cuts = sorted(c for c in cuts if 0 < c[0] < height)
    while height - y > PAGE_MAX:
        fit = [c for c in cuts if y < c[0] <= y + PAGE_MAX]
        sec = [c for c in fit if c[1] == "s" and c[0] - y >= PAGE_MAX / 2]
        nxt = (sec or fit or [c for c in cuts if c[0] > y][:1] or [None])[-1]
        if not nxt: break
        y = nxt[0]; ys.append(y)
    return ys + [height]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    src = find_file(args[0])
    chrome = os.environ.get("CHROME") or next((c for c in CHROMES if os.path.exists(c)), None)
    if not chrome:
        sys.exit("Google Chrome is needed to check the page and make the PDF. Install it from google.com/chrome, then run this again.")
    env = dict(os.environ, CHROME=chrome)

    # 1 build (build.py checks the file first and stops with a list of what to fix)
    b = run([sys.executable, os.path.join(GEN, "build.py"), src], env=env)
    warnings = [l[len("warning: "):] for l in b.stdout.splitlines() if l.startswith("warning: ")]
    confirm = [l[len("confirm: "):] for l in b.stdout.splitlines() if l.startswith("confirm: ")]
    if b.returncode != 0:
        print(b.stdout.replace("warning: ", "Worth a look: ").replace("confirm: ", "Confirm with the teammate: "), b.stderr, sep="")
        sys.exit(1)
    html = next(l for l in b.stdout.splitlines() if l.endswith(".html"))
    out = os.path.dirname(html)
    report = json.load(open(os.path.join(out, "report.json")))

    # 2 render it at phone width: page height, text that runs past its card, contrast
    m = run([sys.executable, os.path.join(TOOLS, "measure.py"), html, "390"], env=env)
    hm = re.search(r"page height (\d+)px", m.stdout)
    if not hm:
        print(m.stdout, m.stderr)
        sys.exit("Chrome couldn't render the page. Is Chrome up to date and allowed to run?")
    height = int(hm.group(1))
    hc = re.search(r"^CUTS (.*)$", m.stdout, re.M)
    pages = page_breaks(json.loads(hc.group(1)) if hc else [], height)
    hk = re.search(r"^CARDS (.*)$", m.stdout, re.M)
    split = [y for y in pages[1:-1] for a, b in (json.loads(hk.group(1)) if hk else []) if a < y < b]
    if split:   # never expected: cut points only come from gaps between cards
        sys.exit(f"A PDF page break would cut through a card (at {split[0]}px). Tell the designer; the page itself is fine.")
    over = [l[len("OVERFLOW"):].strip() for l in m.stdout.splitlines() if l.startswith("OVERFLOW")]
    contrast = [l.strip() for l in m.stdout.splitlines() if "FAIL" in l and not any(k in l for k in KNOWN_CONTRAST)]

    # 3 PDF
    pdf = os.path.join(out, os.path.basename(html)[:-5] + ".pdf")
    if "--no-pdf" not in sys.argv:
        title = re.search(r"<title>(.*?)</title>", open(html).read()).group(1)
        p = run(["/bin/zsh", os.path.join(TOOLS, "pdf.sh"), html, pdf, *map(str, pages)], env=dict(env, PDF_TITLE=__import__("html").unescape(title)))
        if p.returncode != 0 or not os.path.exists(pdf):
            print(p.stdout, p.stderr)
            sys.exit("The PDF step failed. It needs the Xcode command line tools: run  xcode-select --install")
        shot = os.path.join(TOOLS, ".tmp", "_shot.png")
        if os.path.exists(shot):
            os.replace(shot, os.path.join(out, "preview-full-page.png"))

    # 4 what to tell the person
    rel = lambda p: os.path.relpath(p, ROOT)
    print(f"Page: {rel(html)}")
    if "--no-pdf" not in sys.argv:
        print(f"PDF:  {rel(pdf)}  ({len(pages) - 1} pages)")
    problems = 0
    if confirm:
        problems += len(confirm)
        print("\nConfirm with the teammate before sending:")
        for c in confirm:
            print("  -", c)
    if over:
        problems += len(over)
        print("\nText that doesn't fit (shorten it in the household file):")
        for o in over:
            print("  -", re.sub(r"^\d+\s+(\+0px past \[shelf\] )?", "", o))
    if report.get("missing_art"):
        print("\nNo picture yet, so the card shows an icon for its kind, or nothing (ask the designer to draw it):")
        for x in report["missing_art"]:
            print("  -", x)
    bare = [x.split(":")[0] for x in report.get("auto_art", []) if x.endswith(": none")]
    if bare:
        print("\nThese cards name no food and have no picture (that's fine):")
        for x in bare:
            print("  -", x)
    if report.get("off_topic_art"):
        problems += len(report["off_topic_art"])
        print("\nPictures that don't match their card (remove the `art` or name the food in the text):")
        for x in report["off_topic_art"]:
            print("  -", x)
    tiles = sorted(set(report.get("text_logos", [])))
    if tiles:
        print("\nShown as a text tile, because there's no logo for them (that's fine):")
        for x in tiles:
            print("  -", x)
    if report.get("stand_ins"):
        print("\nUsing a similar picture for now:")
        for x in report["stand_ins"]:
            print("  -", x)
    if report.get("unknown_people"):
        problems += 1
        print("\nMeal rows for people who aren't in the house (they were left out):", ", ".join(report["unknown_people"]))
    if warnings:
        print("\nWorth a look:")
        for w in warnings:
            print("  -", w)
    if contrast and "--contrast" in sys.argv:
        print("\nHard to read (contrast):")
        for c in contrast:
            print("  -", c)
    print("\nReady to send." if not problems else "\nFix the items above and run this again before sending.")
    sys.exit(2 if problems else 0)


main()
