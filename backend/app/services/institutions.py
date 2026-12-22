"""Map the university filter chips in the UI to the affiliation labels stored in the database.

Affiliation labels come from the faculty list keys used at fetch time, so one school has
several spellings ("UC Berkeley CS", "Berkeley_EECS", "Georgia_Tech_ECE"). A chip matches a
label when the label starts with one of the chip's prefixes, or equals the prefix with
surrounding spaces removed (so "UW " matches "UW" and "UW CS" but not "UWisconsin CS").
"""

CHIP_PREFIXES: dict[str, tuple[str, ...]] = {
    "Berkeley": ("Berkeley", "UC Berkeley"),
    "CMU": ("CMU", "Carnegie Mellon"),
    "UPenn": ("UPenn", "Penn Wharton", "Penn_"),
    "Johns Hopkins": ("Johns Hopkins", "Johns_Hopkins"),
    "UCSD": ("UCSD", "UC San Diego"),
    "UCSB": ("UCSB", "UC Santa Barbara"),
    "UMich": ("UMich", "University of Michigan"),
    "Georgia Tech": ("Georgia Tech", "Georgia_Tech"),
    "UT Austin": ("UT Austin", "UT_Austin"),
    "UW": ("UW ", "UW_"),
    "Wisconsin": ("Wisconsin", "UWisconsin"),
    "Maryland": ("Maryland", "UMaryland", "UMD"),
    "Pittsburgh": ("Pittsburgh",),
}

# Labels deliberately reachable only without a university filter.
UNLISTED = frozenset({"Penn State Materials Science"})


def prefixes_for(chip: str) -> tuple[str, ...]:
    """Affiliation prefixes for a chip; an unknown chip is its own prefix."""
    return CHIP_PREFIXES.get(chip, (chip,))


def label_matches(label: str, chip: str) -> bool:
    """Same rule as the SQL filter in search._build_university_filter (case-insensitive)."""
    low = label.lower()
    return any(
        low.startswith(p.lower()) or low == p.strip().lower()
        for p in prefixes_for(chip)
    )


def display_affiliation(label: str | None) -> str | None:
    """Readable label for the UI: "Johns_Hopkins_Biostatistics" -> "Johns Hopkins Biostatistics"."""
    return label.replace("_", " ") if label else label
