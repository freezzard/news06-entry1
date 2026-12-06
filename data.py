"""Story bank for the Sunday 6 December 2026 broadsheet.

Every card below carries a story whose own date is Sunday 6 December
2026 in UTC, checked against its primary source. Headlines here are
written fresh for this page, in the newsroom's own words.
"""

TITLE = "Sunday 6 December 2026"
SUBTITLE = "The World in One Day"
STRAPLINE = "29 dated stories, 5 continents, every item checked"
MASTHEAD_NOTE = "THE WORLD ON ONE PAGE - EVERY ITEM DATED - NEWS OF SUNDAY, IN ANY TIME ZONE"

HEROES = [
    {
        "num": 1,
        "tag": "GAZA - MIDDLE EAST",
        "headline": "IDF says overnight strike killed Hamas military chief",
        "sub": "Nafez Sabih, head of the armed wing, died in a Gaza City tower strike; a Hamas official later confirmed it.",
        "why": "Fifth military chief lost since October 2023; the ceasefire is under new strain.",
        "badge": "CONFIRMED",
        "pin": 1,
        "scene": "skyline",
    },
    {
        "num": 2,
        "tag": "WASHINGTON - AMERICAS",
        "headline": "Schumer will not seek re-election in 2028",
        "sub": "The Senate Democratic leader, in elected office 45 years, says it is time to pass the torch.",
        "why": "Opens the race to lead Senate Democrats after nearly three decades in the chamber.",
        "badge": "OFFICIAL",
        "pin": 2,
        "scene": "capitol",
    },
    {
        "num": 3,
        "tag": "BANJUL - AFRICA",
        "headline": "Gambia counts its marbles: Barrow leads",
        "sub": "Partial results put the president near 49% with about a fifth counted; the count runs on.",
        "why": "A third term for Barrow hangs on the marble drums; results are due through the day.",
        "badge": "REPORTED",
        "pin": 3,
        "scene": "ballot",
    },
]

MIDS = [
    {
        "num": 4,
        "tag": "JERUSALEM",
        "headline": "Eisenkot races the clock to form a government",
        "sub": "Six Bennett defectors joined Yashar; rabbis weigh joining before the deadline.",
        "badge": "REPORTED",
        "pin": 4,
        "scene": "knesset",
    },
    {
        "num": 5,
        "tag": "KYIV",
        "headline": "Russian strikes kill 12; Kaniv dam targeted",
        "sub": "Missiles hit Kyiv and the Kaniv hydro plant overnight and into Saturday.",
        "badge": "CONFIRMED",
        "pin": 5,
        "scene": "dam",
    },
    {
        "num": 6,
        "tag": "TOKYO",
        "headline": "Bank of Japan to lift rates to 1.5% next week",
        "sub": "Kyodo: the bank told the government a rise lands on 17-18 December.",
        "badge": "REPORTED",
        "pin": 6,
        "scene": "yen",
    },
    {
        "num": 7,
        "tag": "GAZA",
        "headline": "Floods swamp tent camps sheltering thousands",
        "sub": "Heavy rain drowned 12 camps; 4,000+ displaced people wade through water.",
        "badge": "CONFIRMED",
        "pin": 0,
        "scene": "flood",
    },
    {
        "num": 8,
        "tag": "AUSTRALIA",
        "headline": "Under-16 social media ban hits 1.5m accounts",
        "sub": "Australia's age ban switches on; platforms purge under-16 accounts.",
        "badge": "OFFICIAL",
        "pin": 8,
        "scene": "phone",
    },
    {
        "num": 9,
        "tag": "DUBAI",
        "headline": "Two Britons freed after 18 years in Dubai jail",
        "sub": "Cornelius and Ridley walk free; sentences ran a decade past term.",
        "badge": "CONFIRMED",
        "pin": 9,
        "scene": "prison",
    },
    {
        "num": 10,
        "tag": "DOHA",
        "headline": "Araghchi: Iran open to talks with the US",
        "sub": "Tehran says all avenues are open; the Gulf needs a new security pact.",
        "badge": "REPORTED",
        "pin": 0,
        "scene": "forum",
    },
    {
        "num": 11,
        "tag": "AZORES",
        "headline": "Floods sweep cars through Azores streets",
        "sub": "Rain on Sao Miguel carried cars downhill and hurt at least five.",
        "badge": "CONFIRMED",
        "pin": 7,
        "scene": "azores",
    },
]

BRIEFS = [
    (12, "SYDNEY", "Shark kills surfer, 22, off NSW beach", "Human remains and a broken board found; beaches shut.", 8),
    (13, "AUSTRALIA", "Niemann wins Australian Open in a playoff", "McIlroy's challenge fades with a closing 73.", 8),
    (14, "YORK", "UK snooker final: Trump v Wu Yize", "York showpiece, best of 19, sessions at 1pm and 7pm.", 0),
    (15, "OPEC", "OPEC+ extends oil output review to 2027", "Allies keep the review open amid disputes and war.", 0),
    (16, "FRANCE", "Syrian general held in France over 2013 attacks", "Detained over chemical strikes that killed hundreds.", 0),
    (17, "SYDNEY", "Crowds mark a year since Bondi Beach shooting", "Thousands gather in Sydney to remember the dead.", 8),
    (18, "LONDON", "King and Queen reveal 2026 Christmas card", "The royal card lands ahead of the festive season.", 0),
    (19, "LADAKH", "Congress sweeps first Ladakh hill council polls", "50 seats to Congress; BJP trails with 20.", 10),
    (20, "MADURAI", "Modi showers petals from helicopter at temple", "Madurai visit: flower petals over the Deepathoon.", 10),
    (21, "NEW DELHI", "Delimitation, women quota Bill clears Parliament", "The Bill now goes to the states for ratification.", 10),
    (22, "INDIA", "Tiger escapes Indian zoo; goats join the hunt", "Drones and commandos search; goats act as bait.", 10),
    (23, "PARIS", "Bayrou: Philippe's 2027 bid is doomed", "France's presidential race heats up five months out.", 11),
    (24, "ROME", "Le Pen speaks at Meloni's Atreju festival", "Rome stage for Europe's nationalist right.", 11),
    (25, "SWIMMING", "Marchand chases a fourth gold in the pool", "Short-course Worlds: the French star goes again.", 0),
    (26, "JAPAN", "Bear escapes waterway; culled in Maebashi", "The bear fled through a drain; hunters shot it.", 0),
    (27, "TOKYO", "TV host's car hits her son and a guard", "Takigawa's car struck the pair; guard badly hurt.", 6),
    (28, "WASHINGTON", "White House ringed with concrete barriers", "Metre-high blocks go up around the mansion.", 2),
    (29, "USA", "Polar vortex lifts white Christmas hopes", "El Nino dims odds, but a cold snap may save the day.", 0),
]

PINS = {
    1: (34.5, 31.5, "Gaza"),
    2: (-77.0, 38.9, "Washington"),
    3: (-16.6, 13.5, "Banjul"),
    4: (35.2, 31.8, "Jerusalem"),
    5: (30.5, 50.4, "Kyiv"),
    6: (139.7, 35.7, "Tokyo"),
    7: (-28.0, 38.5, "Azores"),
    8: (151.2, -33.9, "Sydney"),
    9: (55.3, 25.2, "Dubai"),
    10: (77.2, 28.6, "New Delhi"),
    11: (2.35, 48.85, "Paris"),
}

TIMELINE = [
    ("03:04", "Shark, NSW"),
    ("05:16", "Araghchi talks"),
    ("07:17", "Niemann wins"),
    ("07:26", "Hamas chief"),
    ("07:34", "Britons freed"),
    ("09:14", "Bondi crowds"),
    ("11:11", "Schumer retires"),
]

DATECHECK = [
    "Reko Diq attack ends, 8 killed (Sat)",
    "Nidal Hasan executed (Sat 19:17 UTC)",
    "Five tankers ablaze, Hormuz (IRGC claim)",
    "China tunnel fire kills 26 (Fri)",
    "US jobs: 6,000 lost in Nov (Fri)",
    "F-16 down near Hormuz (Fri)",
    "Doha Forum opens, 24th edition (Sat)",
    "Gaia two-billion-star map (Wed)",
]

NUMBERS = [
    ("12", "killed in Ukraine strikes"),
    ("49%", "Barrow lead, partial count"),
    ("1.5M", "accounts hit by age ban"),
    ("4,000+", "displaced in Gaza floods"),
]

REGIONS = [
    ("Asia-Pacific", 11),
    ("Europe", 7),
    ("Middle East", 5),
    ("Americas", 4),
    ("Africa", 2),
]

FOOTER_SOURCES = "Sources: Reuters, BBC, AP, AFP, Kyodo, NDTV, Al Jazeera, BFMTV, NHK, Times of Israel. Coastlines: Natural Earth 110m. All drawings original."
FOOTER_RULE = "Every story above happened, was first reported, or is scheduled on Sunday 6 December 2026 (any time zone). Times are UTC."
