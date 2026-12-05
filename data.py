"""News content for the Saturday 5 December 2026 front page.

Every figure here was checked against a source listed in sources.md.
Headlines are kept short on purpose so they fit the page.

Timing: four stories broke late on Friday 4 December in US time and
led Saturday 5 December editions around the world -- the F-16 crash,
the Waltz announcement, the Bolton sentence and the Bitcoin crash.
The Fujian fire broke at 23:50 on Friday night in China and was first
reported on Saturday morning. They are shown as the day's news exactly
as the world's Dec 5 press showed them.
"""

# The three region groups the page uses. "ink" is the strong colour,
# "wash" the pale tint (kept for the map legend and card headers).
REGIONS = [
    {"key": "americas", "title": "AMERICAS",
     "ink": (28, 88, 158), "wash": (226, 236, 248)},
    {"key": "africa", "title": "AFRICA & MIDDLE EAST",
     "ink": (188, 88, 28), "wash": (249, 232, 220)},
    {"key": "apac", "title": "ASIA-PACIFIC",
     "ink": (0, 128, 118), "wash": (222, 240, 238)},
]
REGION = {r["key"]: r for r in REGIONS}

# Short lines for the ticker under the masthead, joined with "  ·  ".
TOPLINES = [
    "F-16 down near Hormuz, pilot rescued",
    "Fujian tunnel fire kills 26",
    "Reko Diq raid: 30 hostages",
    "Bitcoin below $42,000",
    "Waltz named press secretary",
    "Gambia votes",
]

# The six figures in the IN NUMBERS strip. Each numeral is coloured
# with its region's ink.
FIGURES = [
    {"value": "26", "caption": "killed in Fujian tunnel fire", "zone": "apac"},
    {"value": "~30", "caption": "hostages at Reko Diq mine", "zone": "apac"},
    {"value": "950", "caption": "rescued from the mine camp", "zone": "apac"},
    {"value": "$42,000", "caption": "Bitcoin's low, down 22%", "zone": "americas"},
    {"value": "2,800+", "caption": "Gaza shelters flooded", "zone": "africa"},
    {"value": "570", "caption": "meningitis cases in Gaza", "zone": "africa"},
]

# The thirteen drawn stories. Fields:
#   no      -- number on the page and on the map pin
#   zone    -- one of the REGIONS keys
#   flag    -- short label in the coloured pill on the card
#   kicker  -- section line, e.g. "CHINA · DISASTER"
#   head    -- headline
#   deck    -- one or two lines of summary
#   signif  -- "WHY IT MATTERS" line
#   credit  -- sources, separated by " · "
#   verdict -- CONFIRMED / REPORTED (status pill)
#   art     -- which drawn scene tops the card
STORIES = [
    {"no": 1, "zone": "africa", "flag": "PILOT SAFE",
     "kicker": "STRAIT OF HORMUZ \u00b7 CONFLICT",
     "head": "US F-16 down near Hormuz, pilot rescued",
     "deck": "The jet crashed on patrol near the Strait of Hormuz and the pilot ejected; a Saronic Corsair drone boat pulled him from the sea off Oman.",
     "signif": "The war's risks reach US aircrews; cause still unclear.",
     "credit": "WSJ \u00b7 Reuters \u00b7 CENTCOM", "verdict": "REPORTED", "art": "jet"},
    {"no": 2, "zone": "apac", "flag": "26 KILLED",
     "kicker": "CHINA \u00b7 DISASTER",
     "head": "Truck fire traps 26 in Fujian highway tunnel",
     "deck": "A semi-trailer's tyres caught fire in the Jikeng tunnel late Friday; smoke trapped a bus behind it. 22 died at the scene, 4 later in hospital.",
     "signif": "The world's deadliest road tunnel fire in years.",
     "credit": "CCTV \u00b7 Xinhua \u00b7 Reuters", "verdict": "CONFIRMED", "art": "tunnel"},
    {"no": 3, "zone": "apac", "flag": "~30 HOSTAGES",
     "kicker": "PAKISTAN \u00b7 ATTACK",
     "head": "Militants storm Reko Diq mine, seize foreign workers",
     "deck": "Balochistan Liberation Front fighters blasted into Barrick's copper-gold camp; 5 killed, 950 rescued, about two dozen still held, incl. 2 Australians.",
     "signif": "Separatists strike the world's biggest undeveloped copper-gold deposit.",
     "credit": "Al Jazeera \u00b7 CNN \u00b7 AP", "verdict": "CONFIRMED", "art": "mine"},
    {"no": 4, "zone": "americas", "flag": "\u221222%",
     "kicker": "MARKETS \u00b7 CRYPTO",
     "head": "Bitcoin crashes below $42,000 on AI encryption fears",
     "deck": "Bitcoin fell 22% to $41,985, its lowest since January 2024.",
     "signif": "A post-quantum warning from US agencies turned a sell-off into a rout.",
     "credit": "Bloomberg \u00b7 CoinDesk", "verdict": "CONFIRMED", "art": "chart"},
    {"no": 5, "zone": "americas", "flag": "JAN 1, 2027",
     "kicker": "US \u00b7 WHITE HOUSE",
     "head": "Trump names UN envoy Waltz press secretary",
     "deck": "Waltz returns as press secretary from Jan 1, 2027.",
     "signif": "The third press secretary of Trump's second term.",
     "credit": "AP \u00b7 Haaretz", "verdict": "CONFIRMED", "art": "podium"},
    {"no": 6, "zone": "americas", "flag": "6 MONTHS",
     "kicker": "US \u00b7 JUSTICE",
     "head": "John Bolton jailed for six months over classified diaries",
     "deck": "Bolton, 78, pleaded guilty in June; also pays a $2.25m fine.",
     "signif": "A former Trump aide jailed under the Espionage Act.",
     "credit": "Haaretz \u00b7 AP", "verdict": "CONFIRMED", "art": "court"},
    {"no": 7, "zone": "africa", "flag": "NO INJURIES",
     "kicker": "SAUDI ARABIA \u00b7 RED SEA",
     "head": "Houthi missile strikes Farasan port pier",
     "deck": "Missile hit Farasan Port pier; limited damage, no injuries.",
     "signif": "The Gulf war spills onto Saudi soil again.",
     "credit": "Xinhua \u00b7 Reuters", "verdict": "CONFIRMED", "art": "ship"},
    {"no": 8, "zone": "africa", "flag": "12 CAMPS",
     "kicker": "GAZA \u00b7 HUMANITARIAN",
     "head": "Winter storms flood Gaza tent camps",
     "deck": "12 camps flooded; 2,800+ shelters damaged, 570 meningitis cases.",
     "signif": "A fourth winter in tents, with disease rising as floodwater mixes with sewage.",
     "credit": "UN \u00b7 WHO \u00b7 CGTN", "verdict": "CONFIRMED", "art": "flood"},
    {"no": 9, "zone": "africa", "flag": "1.15M VOTERS",
     "kicker": "GAMBIA \u00b7 ELECTION",
     "head": "Gambia votes as Barrow seeks a third term",
     "deck": "Barrow seeks a third term against six challengers; 1.15m voters.",
     "signif": "The result decides how long one leader can hold power.",
     "credit": "AP", "verdict": "CONFIRMED", "art": "vote"},
    {"no": 10, "zone": "americas", "flag": "FILING DELAYED",
     "kicker": "US \u00b7 TECH",
     "head": "Nvidia delays quarterly filing in Huang probe",
     "deck": "Nvidia to delay its 10-Q filing amid the probe into CEO Huang.",
     "signif": "The AI trade's flagship stock under a cloud.",
     "credit": "Bloomberg \u00b7 Reuters", "verdict": "CONFIRMED", "art": "chip"},
    {"no": 11, "zone": "africa", "flag": "33 ABOARD",
     "kicker": "UAE \u00b7 SHIPPING",
     "head": "Indian tanker hit by projectile off Fujairah",
     "deck": "MT Desh Viraat hit at Fujairah anchorage; 33 crew aboard.",
     "signif": "Attacks on Gulf shipping spread beyond the Strait of Hormuz.",
     "credit": "WION \u00b7 Reuters", "verdict": "REPORTED", "art": "tanker"},
    {"no": 12, "zone": "apac", "flag": "$5BN BY 2031",
     "kicker": "WORLD BANK \u00b7 MINERALS",
     "head": "World Bank backs critical-minerals pact with India",
     "deck": "The Bank announced a compact with India and eight other countries to mobilise $5bn in private capital for critical minerals by 2031.",
     "signif": "A supply-chain answer to China's grip on minerals.",
     "credit": "World Bank \u00b7 Inshorts", "verdict": "CONFIRMED", "art": "deal"},
    {"no": 13, "zone": "apac", "flag": "IN 10 DAYS",
     "kicker": "INDIA\u2013EU \u00b7 TRADE",
     "head": "India\u2013EU free trade deal set for signing",
     "deck": "India is set to sign a free trade agreement with the EU in Brussels in about ten days, with PM Modi travelling for the signing.",
     "signif": "The biggest trade deal of the year nears the finish line.",
     "credit": "Inshorts", "verdict": "REPORTED", "art": "deal"},
]

# The sixteen one-line briefs beside the map, in reading order
# (two columns, left column first).
BRIEFS = [
    {"tag": "FORT HOOD", "text": "Hasan execution by firing squad set for today", "credit": "AP"},
    {"tag": "IRAN", "text": "Pezeshkian: ready for dialogue, right to self-defence", "credit": "Reuters"},
    {"tag": "UK", "text": "Spy chief warns on Iran's moves in Hormuz", "credit": "Arab Times"},
    {"tag": "TSMC", "text": "Clarifies US investment is $265bn, not $365bn", "credit": "Inshorts"},
    {"tag": "CHROME", "text": "Google to distrust some HTTPS certificates", "credit": "MyBroadband"},
    {"tag": "TRUMP MEDIA", "text": "Margin call on $200m Bitcoin-backed loan", "credit": "TradingView"},
    {"tag": "SOMALIA", "text": "MPs scuffle with minister in parliament", "credit": "EuropeSays"},
    {"tag": "SUDAN", "text": "Row over drone strike on UN compound", "credit": "EuropeSays"},
    {"tag": "PARDON", "text": "Billie Holiday granted posthumous pardon", "credit": "Rep. Online"},
    {"tag": "HEALTH", "text": "US measles cases near 7,000 in 2026: CDC", "credit": "Xinhua"},
    {"tag": "OECD", "text": "Global growth seen at 3.2% in 2026", "credit": "Xinhua"},
    {"tag": "NIFTY", "text": "Goldman sees 28,500 by end-2027", "credit": "Inshorts"},
    {"tag": "AI", "text": "Gates: AI unlike any prior technology", "credit": "Axios"},
    {"tag": "PRESS", "text": "Justice Dept eyes easier journalist prosecutions", "credit": "Rep. Online"},
    {"tag": "ICE", "text": "Agent shoots man in the back, Trump Day 684", "credit": "Rep. Online"},
    {"tag": "F-16", "text": "Iran claims jet was hit by friendly fire", "credit": "WION"},
]

# Stories that were checked and left out because they are not Dec 5 news.
NOT_TODAY = (
    "4 Dec: Papua unrest (62 killed); US jobs \u22126,000; Lagarde WEF chair; "
    "Cuba leaflets; Ebola 12,550; Abby Choi verdict; Kyiv strike (2); "
    "Tunisia boat (23) \u00b7 3 Dec: Kyiv mall; Sarov blast (5); Nepal floods"
)
