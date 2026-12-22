"""Which university does a faculty-list label like "MIT Economics" mean?

Each school maps to its OpenAlex institution ID (looked up once on 2026-12-21 and
checked by hand) and to words that name it in an ORCID employment record.
OpenAlex filters on these IDs include sub-schools (Harvard Chan, MIT Broad, ...).
"""

import re

MIT = ("I63966007", ["massachusetts institute of technology", "mit"])
STANFORD = ("I97018004", ["stanford"])
BERKELEY = ("I95457486", ["university of california berkeley", "uc berkeley"])
CMU = ("I74973139", ["carnegie mellon"])
CALTECH = ("I122411786", ["california institute of technology", "caltech"])
HARVARD = ("I136199984", ["harvard"])
PRINCETON = ("I20089843", ["princeton university"])
YALE = ("I32971472", ["yale"])
COLUMBIA = ("I78577930", ["columbia university"])
CORNELL = ("I205783295", ["cornell"])
UCHICAGO = ("I40347166", ["university of chicago"])
NORTHWESTERN = ("I111979921", ["northwestern university"])
DUKE = ("I170897317", ["duke"])
UPENN = ("I79576946", ["university of pennsylvania", "wharton"])
JHU = ("I145311948", ["johns hopkins"])
BROWN = ("I27804330", ["brown university"])
NYU = ("I57206974", ["new york university", "nyu"])
UCLA = ("I161318765", ["university of california los angeles", "ucla"])
UCSD = ("I36258959", ["university of california san diego", "uc san diego", "ucsd"])
UCSB = (
    "I154570441",
    ["university of california santa barbara", "uc santa barbara", "ucsb"],
)
UCI = ("I204250578", ["university of california irvine", "uc irvine"])
UCR = ("I103635307", ["university of california riverside", "uc riverside"])
UCSC = ("I185103710", ["university of california santa cruz", "uc santa cruz"])
UCDAVIS = ("I84218800", ["university of california davis", "uc davis"])
SDSU = ("I26538001", ["san diego state"])
UIUC = ("I157725225", ["university of illinois", "urbana"])
UMICH = ("I27837315", ["university of michigan"])
GATECH = ("I130701444", ["georgia institute of technology", "georgia tech"])
EMORY = ("I150468666", ["emory"])
UTAUSTIN = ("I86519309", ["texas at austin", "ut austin"])
TAMU = ("I91045830", ["texas a&m", "texas a & m"])
UW = ("I201448701", ["university of washington"])
WISCONSIN = ("I135310074", ["university of wisconsin"])
MINNESOTA = ("I130238516", ["university of minnesota"])
PURDUE = ("I219193219", ["purdue"])
UMD = ("I66946132", ["university of maryland"])
USC = ("I1174212", ["southern california"])
RICE = ("I74775410", ["rice university"])
UNC = ("I114027177", ["north carolina at chapel hill", "chapel hill"])
NCSTATE = ("I137902535", ["north carolina state", "nc state"])
UMASS = ("I24603500", ["massachusetts amherst", "umass"])
OSU = ("I52357470", ["ohio state"])
BU = ("I111088046", ["boston university"])
VT = ("I859038795", ["virginia tech", "virginia polytechnic"])
UVA = ("I51556381", ["university of virginia"])
RUTGERS = ("I102322142", ["rutgers"])
UTAH = ("I223532165", ["university of utah"])
DELAWARE = ("I86501945", ["university of delaware"])
PITT = ("I170201317", ["university of pittsburgh"])
IASTATE = ("I173911158", ["iowa state"])

# Label start -> schools. The longest matching start wins, so "Penn State" beats
# "Penn" and "UC San Diego" beats "UC". An empty list means "not a school we cover".
_PREFIXES = {
    "MIT": [MIT],
    "Stanford": [STANFORD],
    "Berkeley": [BERKELEY],
    "UC Berkeley": [BERKELEY],
    "CMU": [CMU],
    "Carnegie Mellon": [CMU],
    "Caltech": [CALTECH],
    "Harvard": [HARVARD],
    "Princeton": [PRINCETON],
    "Yale": [YALE],
    "Columbia": [COLUMBIA],
    "Cornell": [CORNELL],
    "UChicago": [UCHICAGO],
    "Northwestern": [NORTHWESTERN],
    "Duke": [DUKE],
    "UPenn": [UPENN],
    "Penn": [UPENN],
    "Penn State": [],
    "Johns Hopkins": [JHU],
    "Brown": [BROWN],
    "NYU": [NYU],
    "UCLA": [UCLA],
    "UCSD": [UCSD],
    "UC San Diego": [UCSD],
    "UCSB": [UCSB],
    "UC Santa Barbara": [UCSB],
    "UCI": [UCI],
    "UC Irvine": [UCI],
    "UCR": [UCR],
    "UCSC": [UCSC],
    "UC Davis": [UCDAVIS],
    "SDSU": [SDSU],
    "UIUC": [UIUC],
    "UMich": [UMICH],
    "University of Michigan": [UMICH],
    "Georgia Tech": [GATECH],
    "Georgia Tech/Emory": [GATECH, EMORY],
    "Emory": [EMORY],
    "UT": [UTAUSTIN],
    "Texas A&M": [TAMU],
    "UW": [UW],
    "Wisconsin": [WISCONSIN],
    "UWisconsin": [WISCONSIN],
    "Minnesota": [MINNESOTA],
    "Purdue": [PURDUE],
    "Maryland": [UMD],
    "UMaryland": [UMD],
    "UMD": [UMD],
    "USC": [USC],
    "Rice": [RICE],
    "UNC": [UNC],
    "NC State": [NCSTATE],
    "UMass": [UMASS],
    "Ohio State": [OSU],
    "Boston University": [BU],
    "Virginia Tech": [VT],
    "UVA": [UVA],
    "Rutgers": [RUTGERS],
    "Utah": [UTAH],
    "Delaware": [DELAWARE],
    "Pittsburgh": [PITT],
    "Iowa State": [IASTATE],
}


def schools_for(label: str | None) -> list[tuple[str, list[str]]]:
    """The (OpenAlex ID, ORCID words) of each school a label means; [] if none."""
    text = " ".join(re.split(r"[ _]+", (label or "").strip()))
    best = ""
    for prefix in _PREFIXES:
        starts = text == prefix or text.startswith(prefix + " ")
        if starts and len(prefix) > len(best):
            best = prefix
    return _PREFIXES.get(best, [])


def institution_ids(label: str | None) -> list[str]:
    return [oa_id for oa_id, _ in schools_for(label)]


def names_school(text: str, label: str | None) -> bool:
    """Does an organization name like "Harvard T.H. Chan School" name the label's school?"""
    text = " ".join(re.sub(r"[^a-z0-9&]+", " ", text.lower()).split())
    return any(
        re.search(rf"\b{re.escape(w)}\b", text)
        for _, words in schools_for(label)
        for w in words
    )
