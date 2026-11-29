#!/usr/bin/env python3
"""I need support now, and Start here. python3 tools/test_start_pages.py

000, Lifeline and healthdirect sit above any grounding or breathing.
Box breathing is marked so the existing breath-hold setting can hide it.
Start here keeps the independent-directory framing and the withdrawal safety note.
"""
import glob, os, re, sys
from html import unescape

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(root)
fails = 0

def ok(cond, msg):
    global fails
    print(("ok " if cond else "FAIL ") + msg)
    if not cond:
        fails += 1

def main_of(src):
    return src[src.find('<main id="main">'):src.find("</main>")]

now = open("support-now.html", encoding="utf-8").read()
start = open("start-here.html", encoding="utf-8").read()
now_m = unescape(main_of(now))
start_m = unescape(main_of(start))

# Crisis numbers are the first thing on support-now, before the heading,
# before grounding, and before any breathing player or disclosure.
top = now_m[:now_m.find('id="ground"')]
# "More info" disclosures may add detail. The call links themselves stay outside them.
visible = re.sub(r"<details\b.*?</details>", "", top, flags=re.S)
lines = now_m[now_m.find('<ul class="help-lines"'):now_m.find("</ul>")]
ok(now_m.find("tel:000") < now_m.find("tel:131114") < now_m.find("tel:1800022222") < now_m.find("<h1"),
   "000, Lifeline and healthdirect come before the heading")
ok(now_m.find("<h1") < now_m.find('id="ground"') < now_m.find('id="breathe"'),
   "heading, then grounding, then breathing")
ok("<details" not in lines, "the top three numbers are not in a disclosure")
ok('id="now"' in top and "Call 000" in top and "Lifeline" in top and "13 11 14" in top, "000 and Lifeline visible at the top")
ok("1800 022 222" in visible and "healthdirect" in visible, "healthdirect 1800 022 222 above grounding, not only inside More info")
for dial, label in (
    ("1300659467", "Suicide Call Back"),
    ("139276", "13YARN"),
    ("1300224636", "Beyond Blue"),
    ("1800250015", "National Alcohol and Other Drug Hotline"),
    ("1800858858", "National Gambling Helpline"),
    ("1800551800", "Kids Helpline"),
    ("1800737732", "1800RESPECT"),
):
    ok(f"tel:{dial}" in visible and label in visible, f"{label} above grounding, not only inside More info")
ok("sms:0477131114" in visible, "Lifeline text number above grounding")
ok("data-breath" not in top, "no breathing player above grounding")

# Breath-hold safety: slow out-breath always, box breathing inside the hold block.
slow = now_m.find('data-breath="breath-46"')
hold = now_m.find("data-breath-hold")
box = now_m.find('data-breath="breath-box"')
ok(slow != -1 and hold != -1 and slow < hold < box, "slow out-breath before the hold block; box breathing inside it")
ok('data-health="hideHolds"' in now_m and "data-holds-hidden-note" in now_m and "data-show-holds" in now_m,
   "existing hide-holds control, note and show button")
rest_ids = now_m.replace('id="b-min-slow"', "").replace('id="b-min-box"', "")
ok('id="b-min-slow"' in now_m and 'id="b-min-box"' in now_m and 'id="b-min"' not in rest_ids,
   "the two breathing players have distinct ids")
ok("Walking in a few minutes late, or just sitting and listening, is completely fine." in now_m, "late or listening is fine")
ok('href="meetings.html"' in now_m and "does not host these meetings" in now_m, "meeting finder, and HomeCircle does not host")
ok("isn't affiliated with or endorsed by" in now_m, "no implied affiliation")
ok("HomeCircle is support, not medical care." in now_m or "HomeCircle is not a medical device" in now_m, "support, not medical care")

# Start here: safety note first, then the meeting picture, then the optional outline.
ok(start_m.find('id="safety"') < start_m.find('id="first-meeting"') < start_m.find('id="first-30"'),
   "safety note, then first meeting, then first 30 days")
safety = start_m[start_m.find('id="safety"'):start_m.find('id="first-meeting"')]
ok("tel:000" in safety and "tel:1800022222" in safety, "000 and healthdirect in the safety note")
ok("sedatives" in safety and "benzodiazepines" in safety and "benzos" in safety and "suddenly" in safety,
   "don't stop heavy drinking or sedatives suddenly")
ok("without a doctor" in safety, "without a doctor")
ok("does not host, run or organise meetings" in start_m, "HomeCircle does not host meetings")
ok("independent directory" in start_m, "independent directory framing")
ok("isn't affiliated with or endorsed by" in start_m, "no implied affiliation on start here")
ok("not a meeting run by HomeCircle" in start_m, "a listing is not a meeting run by HomeCircle")
ok('href="meetings.html"' in start_m, "links to the meetings directory")
ok("Walking in a few minutes late, or just sitting and listening, is completely fine." in start_m, "late or listening is fine")
ok("You don't have to speak." in start_m, "you don't have to speak")
ok("no account" in start_m and "free" in start_m.lower(), "free and no account")
ok("Optional." in start_m, "first 30 days is optional")
for week in ("Week 1. Show up once", "Week 2. Come back, or try another", "Week 3. One small contact, if you want it", "Week 4. One thing you can repeat"):
    ok(week in start_m, week)
ok("not a day-by-day withdrawal timeline" in start_m, "says it is not a withdrawal timeline")
ok("This page is not a treatment plan." in start_m, "not a treatment plan")
ok('href="support-now.html"' in start_m, "links to I need support now")

# Guardrails on both new pages.
for name, src in (("support-now", now_m), ("start-here", start_m)):
    text = re.sub(r"<[^>]+>", " ", src)
    ok("fully accessible" not in text.lower(), name + ": no fully accessible claim")
    ok(not re.search(r"your body heals|heals in \d+|Day \d+|we host|our meetings", text, re.I),
       name + ": no healing promise, day count, or hosting claim")
    ok("powerless over alcohol" not in text.lower() and "God as we understood" not in text,
       name + ": no AA step wording")
    ok(not re.search(r"cost-benefit|change plan worksheet", text, re.I), name + ": no SMART worksheet wording")
    ok('id="help-pill"' in open(name + ".html", encoding="utf-8").read(), name + ": Help pill")
    ok("noindex" not in open(name + ".html", encoding="utf-8").read(), name + ": not noindex")

# Wired from the homepage, Help, meetings, the footer and the sitemap.
home = open("index.html", encoding="utf-8").read()
ok('href="support-now.html"' in home and 'href="start-here.html"' in home and 'href="start-here.html#first-meeting"' in home,
   "homepage links to both pages")
ok('href="support-now.html"' in open("help.html", encoding="utf-8").read(), "Help page links to I need support now")
ok('href="start-here.html#first-meeting"' in open("meetings.html", encoding="utf-8").read(), "meetings page links to what to expect")
pages = sorted(glob.glob("*.html") + glob.glob("library/*.html") + glob.glob("families/*.html"))
missing_now = [f for f in pages if not re.search(r'href="(\.\./)?support-now\.html">I need support now<', open(f, encoding="utf-8").read())]
missing_start = [f for f in pages if not re.search(r'href="(\.\./)?start-here\.html">Start here<', open(f, encoding="utf-8").read())]
ok(not missing_now, f"footer link I need support now on every page ({len(pages)}; missing: {missing_now})")
ok(not missing_start, f"footer link Start here on every page ({len(pages)}; missing: {missing_start})")
site = open("sitemap.xml", encoding="utf-8").read()
ok("https://homecircle.au/support-now.html" in site and "https://homecircle.au/start-here.html" in site, "both pages in sitemap.xml")

print(f"{'FAILED' if fails else 'passed'}: {fails} failure(s)")
sys.exit(1 if fails else 0)
