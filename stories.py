"""Editorial data for THE WORLD IN ONE DAY, Friday 4 December 2026.

Master database locked 2026-12-05: 54 verified stories across
12 regions (Africa 0). This file holds the approved 31-story
shortlist for the infographic: 3 heroes, 10 cards, 18 ALSO lines.
The other 23 verified records stay in the research database and
are listed with exclusion reasons in RESEARCH-LOCK.md.

Every headline, figure and source below was verified against a
primary or wire source dated 4 December 2026 UTC. Tolls from
different days are never merged. Cumulative tolls are worded as
announcements, not as deaths on 4 December.

Tuple: (n, tier, region, field, kicker, headline, summary, why,
source, status, scene, lon, lat). Tier 1 hero, 2 card, 3 ALSO.
"""

STORIES = [
    (1, 1, "E. EUROPE", "War", "UKRAINE · KYIV",
     "Ballistic Missiles Hit Kyiv, Killing Two",
     "Russian ballistic missiles hit Kyiv on Friday evening. "
     "Two killed; at least eleven wounded, the mayor said "
     "twelve including two 16-year-olds.",
     "It was a second straight evening of strikes on the "
     "capital as winter deepens.",
     "Reuters", "CONFIRMED", "kyiv", 30.5, 50.4),
    (2, 1, "S. ASIA", "Economy", "INDIA · CENTRAL BANK",
     "India Surprises With Half-Point Rate Rise to 6%",
     "The Reserve Bank lifted its repo rate to 6.00% on "
     "Friday, a second rise in two meetings as inflation "
     "breached 6%.",
     "Borrowing costs now rise for 1.4 billion people as "
     "the bank fights price pressures.",
     "Reuters", "OFFICIAL", "rbi", 77.2, 28.6),
    (3, 1, "SE ASIA", "Security", "INDONESIA · PAPUA",
     "Police Announce 62 Dead in Papua Unrest",
     "Police said Friday 62 had died across Papua in days "
     "of unrest, 39 in Wamena; 69 injured, 11,111 displaced. "
     "Cumulative toll.",
     "It is the first full official count of the Papua "
     "violence.",
     "Indonesian National Police (Polri)", "OFFICIAL",
     "papua", 138.9, -4.1),
    (4, 2, "E. ASIA", "Disaster", "CHINA · FUJIAN",
     "Tunnel Truck Fire Kills 26 in Fujian",
     "A heavy lorry caught fire in the Jikeng Tunnel late "
     "on Friday, trapping vehicles in thick smoke. Officials "
     "confirmed 26 dead.",
     "Lorry fire trapped vehicles in thick smoke late on Friday.",
     "CCTV · Fuding Emergency Bureau", "OFFICIAL",
     "tunnel", 120.2, 27.3),
    (5, 2, "MID-EAST", "Gaza", "GAZA · FORCE",
     "Gaza Force Could Enter in 30 to 60 Days",
     "The Board of Peace head told AP on Friday the "
     "international force should enter Gaza within 30 to "
     "60 days, with Palestinian police training in Egypt "
     "to begin very soon.",
     "Police training in Egypt is to begin very soon, Mladenov said.",
     "Associated Press", "OFFICIAL", "gaza", 34.3, 31.3),
    (6, 2, "E. EUROPE", "Defence", "EU · UKRAINE",
     "EU Pays €1.79 Billion for Ukraine Defence",
     "The European Commission disbursed €1.79 billion on "
     "Friday for drones, ammunition and air defence under "
     "the €90 billion Ukraine Support Loan.",
     "Funds cover drones, ammunition and air defence for Kyiv.",
     "European Commission", "OFFICIAL", "eu", 4.4, 50.9),
    (7, 2, "W. EUROPE", "Sanctions", "FRANCE · FLEET",
     "Paris Agrees Tougher Shadow-Fleet Clampdown",
     "Diplomats from about 40 nations agreed in Paris on "
     "Friday to board, inspect and sanction more vessels "
     "in Russia's shadow fleet.",
     "About 40 nations backed boarding and sanctions in Paris.",
     "Associated Press", "OFFICIAL", "fleet", 2.4, 48.9),
    (8, 2, "W. EUROPE", "Labour", "ITALY · STRIKE",
     "General Strike Stops Trains Across Italy",
     "A 24-hour general strike on Friday disrupted rail, "
     "air travel, schools and healthcare, with marches in "
     "Milan, Rome and Naples.",
     "Marches filled Milan, Rome and Naples during the stoppage.",
     "U.S. Embassy Rome", "CONFIRMED", "strike", 12.5, 41.9),
    (9, 2, "N. AMERICA", "Economy", "USA · JOBS",
     "US Payrolls Fall by 6,000 in November",
     "Employers shed 6,000 jobs in November against "
     "forecasts of a gain, the Labor Department reported "
     "on Friday. Unemployment eased to 4.0%.",
     "The fall defied forecasts of a gain; jobless rate eased to 4.0%.",
     "U.S. Bureau of Labor Statistics", "OFFICIAL",
     "jobs", -77.0, 38.9),
    (10, 2, "N. AMERICA", "Law", "USA · COURT",
     "Bolton Sentenced to Six Months in Prison",
     "Former national security adviser John Bolton was "
     "sentenced on Friday to six months for mishandling "
     "classified information, with a fine over $2 million.",
     "He also faces a fine of more than $2 million in the case.",
     "NPR", "OFFICIAL", "bolton", -76.8, 39.0),
    (11, 2, "SE ASIA", "Politics", "PHILIPPINES · SENATE",
     "Duterte Testifies as Defence Rests",
     "Vice President Sara Duterte took the stand on "
     "Friday in her impeachment trial, calling the process "
     "politicised. The defence then rested its case.",
     "She called the process politicised on the stand on Friday.",
     "Reuters", "CONFIRMED", "duterte", 121.0, 14.6),
    (12, 2, "E. ASIA", "Court", "S. KOREA · SEOUL",
     "Court Cuts Yoon Drone Sentence to 23 Years",
     "An appeals court on Friday reduced former President "
     "Yoon Suk Yeol's sentence from 30 to 23 years in the "
     "case over drone flights into Pyongyang.",
     "The court merged two charges into one offence on appeal.",
     "Reuters", "OFFICIAL", "yoon", 127.0, 37.6),
    (13, 2, "OCEANIA", "Weather", "AUSTRALIA · SYDNEY",
     "Sydney Bakes at 39°C in First Summer Heatwave",
     "Sydney reached 39 degrees on Friday in the first "
     "major heatwave of summer, after its warmest night "
     "in almost ten years. Fire bans were in place.",
     "It followed Sydney's warmest night in almost ten years.",
     "Reuters", "OFFICIAL", "sydney", 151.2, -33.9),
    (14, 3, "E. EUROPE", "War", "RUSSIA",
     "Ukraine says it hit Sverdlov plant",
     "", "", "Reuters", "CLAIM", "plant", 43.4, 56.2),
    (15, 3, "E. EUROPE", "Diplomacy", "RUSSIA · G20",
     "Lavrov leads Russia G20 team",
     "", "", "Reuters", "OFFICIAL", "g20", 37.6, 55.8),
    (16, 3, "W. EUROPE", "Energy", "GERMANY",
     "Unions urge green power reforms",
     "", "", "Reuters", "OFFICIAL", "grid", 13.4, 52.5),
    (17, 3, "N. EUROPE", "Politics", "SWEDEN",
     "Centre-right government in office",
     "", "", "Reuters", "OFFICIAL", "sweden", 18.1, 59.3),
    (18, 3, "MID-EAST", "Diplomacy", "IRAN · ECO SUMMIT",
     "Iran hosts ECO summit in Tehran",
     "", "", "Drop Site News", "OFFICIAL", "eco", 51.4, 35.7),
    (19, 3, "MID-EAST", "War", "SAUDI ARABIA",
     "Coalition says missile intercepted",
     "", "", "Petra", "CLAIM", "missile", 46.7, 24.6),
    (20, 3, "MID-EAST", "War", "SYRIA",
     "Israel: six armed suspects killed",
     "", "", "Reuters", "OFFICIAL", "syria", 36.3, 32.5),
    (21, 3, "N. AMERICA", "Politics", "CUBA",
     "Planes drop election leaflets",
     "", "", "Associated Press", "CONFIRMED", "leaflet",
     -82.4, 23.1),
    (22, 3, "S. AMERICA", "Trade", "MERCOSUR",
     "Argentina to head Mercosur",
     "", "", "Reuters", "OFFICIAL", "mercosur", -56.2, -34.9),
    (23, 3, "S. AMERICA", "Economy", "BRAZIL",
     "Trade surplus up 33% to $7.7bn",
     "", "", "Reuters", "OFFICIAL", "trade", -47.9, -15.8),
    (24, 3, "S. AMERICA", "Politics", "COLOMBIA",
     "Committees approve fiscal reform",
     "", "", "Reuters", "OFFICIAL", "fiscal", -74.1, 4.7),
    (25, 3, "S. ASIA", "Politics", "INDIA · PARLIAMENT",
     "President prorogues Parliament",
     "", "", "The Hindu BusinessLine", "OFFICIAL",
     "parliament", 77.5, 28.9),
    (26, 3, "S. ASIA", "Security", "BANGLADESH",
     "BGB bodies found; toll rises to 4",
     "", "", "The Business Standard", "OFFICIAL",
     "border", 92.2, 22.2),
    (27, 3, "E. ASIA", "Security", "TAIWAN · KINMEN",
     "Coast guard drives off 4 ships",
     "", "", "Taiwan Coast Guard Administration", "OFFICIAL",
     "kinmen", 118.3, 24.4),
    (28, 3, "SE ASIA", "Politics", "MYANMAR",
     "Nationalists march on ICJ ruling",
     "", "", "Al Jazeera", "CONFIRMED", "march", 96.2, 16.8),
    (29, 3, "OCEANIA", "Disaster", "FIJI REGION",
     "M6.4 quake, no tsunami threat",
     "", "", "USGS", "OFFICIAL", "fiji", 178.5, -21.9),
    (30, 3, "GLOBAL", "Diplomacy", "UN · NEW YORK",
     "Latin bloc urges fast UN chief pick",
     "", "", "Reuters", "CONFIRMED", "un", -74.0, 40.7),
    (31, 3, "SPACE", "Science", "NASA",
     "NASA releases Artemis II analysis",
     "", "", "NASA", "OFFICIAL", "nasa", None, None),
    (32, 3, "E. EUROPE", "Sport", "POLAND · SPORT",
     "Poland bars Russian athletes",
     "", "", "Reuters", "OFFICIAL", "athlete", 21.0, 52.2),
    (33, 3, "E. EUROPE", "Diplomacy", "RUSSIA · MFA",
     "UK, French envoys summoned",
     "", "", "Reuters", "CONFIRMED", "envoy", 37.6, 55.8),
    (34, 3, "W. EUROPE", "Industry", "GERMANY · VW",
     "IG Metall: no VW deal in 2026",
     "", "", "Reuters", "CONFIRMED", "factory", 13.4, 52.5),
    (35, 3, "W. EUROPE", "Energy", "GERMANY · GRID",
     "Reiche rejects grid nationalisation",
     "", "", "Reuters", "OFFICIAL", "pylon", 13.4, 52.5),
    (36, 3, "W. EUROPE", "Politics", "GERMANY · AfD",
     "Safeguards ready if AfD governs",
     "", "", "Reuters", "OFFICIAL", "shield", 10.0, 53.6),
    (37, 3, "MID-EAST", "Humanitarian", "GAZA · CAMPS",
     "Gaza camps named disaster zones",
     "", "", "Anadolu Agency", "OFFICIAL", "camp", 34.5, 31.5),
    (38, 3, "MID-EAST", "Protests", "LEBANON",
     "Beirut 'day of rage' protests swell",
     "", "", "Reuters", "CONFIRMED", "megaphone", 35.5, 33.9),
    (39, 3, "N. AMERICA", "Health", "USA · NEW YORK",
     "NY reports 2nd measles death",
     "", "", "Reuters", "OFFICIAL", "virus", -76.9, 42.6),
    (40, 3, "N. AMERICA", "Court", "USA · COURT",
     "Judge voids refugee rule",
     "", "", "Reuters", "OFFICIAL", "gavel", -71.1, 42.4),
    (41, 3, "S. ASIA", "Diplomacy", "PAKISTAN · ECO",
     "Shehbaz offers Islamabad talks",
     "", "", "Reuters", "OFFICIAL", "handshake", 51.4, 35.7),
    (42, 3, "E. ASIA", "Security", "S. KOREA · SEOUL",
     "NK sub hull near done, Seoul says",
     "", "", "Reuters", "REPORTED", "submarine", 127.0, 37.6),
    (43, 3, "W. EUROPE", "Religion", "VATICAN",
     "Pope ousts 2 Eastern patriarchs",
     "", "", "Vatican News", "OFFICIAL", "dome", 12.5, 41.9),
    (44, 3, "N. EUROPE", "Politics", "FINLAND",
     "Mayors protest health cuts",
     "", "", "Yle", "REPORTED", "mayor", 24.9, 60.2),
]

# Selected-44 distribution (master locked DB is 54 across the
# same 12 regions; Africa 0 in both).
REGION_COUNTS = [
    ("E. EUROPE", 6), ("W. EUROPE", 7), ("N. EUROPE", 2),
    ("MID-EAST", 6), ("N. AMERICA", 5), ("S. AMERICA", 3),
    ("S. ASIA", 4), ("E. ASIA", 4), ("SE ASIA", 3),
    ("OCEANIA", 2), ("GLOBAL", 1), ("SPACE", 1),
]

DATE_CHECK = (
    "DATE CHECK — not counted in the 44: Hormuz tanker claim "
    "(window Thu night–Fri, unverified) · Kim return (3 Dec UTC) · "
    "Sarov blast 5 dead (3 Dec) · Kyiv mall toll (3 Dec) · "
    "Nepal 3,915 declaration (3 Dec) · WMO El Niño (3 Dec) · "
    "Gambia vote (5 Dec). Africa: no verified 4 Dec story."
)
