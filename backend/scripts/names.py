"""Does a name from a search result belong to the person on our faculty list?

Used by both the Semantic Scholar and the OpenAlex lookups.
"""

import re
import unicodedata

_SUFFIXES = {"jr", "sr", "ii", "iii", "iv"}

# Common short forms of first names: "Will Dow" is "William H. Dow".
_NICKNAMES = {
    "al": "albert",
    "alex": "alexander",
    "andy": "andrew",
    "ben": "benjamin",
    "bill": "william",
    "bob": "robert",
    "charlie": "charles",
    "chris": "christopher",
    "chuck": "charles",
    "dan": "daniel",
    "dave": "david",
    "don": "donald",
    "ed": "edward",
    "greg": "gregory",
    "jeff": "jeffrey",
    "jim": "james",
    "joe": "joseph",
    "jon": "jonathan",
    "ken": "kenneth",
    "kate": "katherine",
    "liz": "elizabeth",
    "matt": "matthew",
    "mike": "michael",
    "nick": "nicholas",
    "pat": "patrick",
    "rob": "robert",
    "ron": "ronald",
    "sam": "samuel",
    "steve": "steven",
    "tom": "thomas",
    "tony": "anthony",
    "will": "william",
}


def clean_name(name: str) -> str:
    """Drop notes like "(UPenn)" and collapse spaces."""
    return " ".join(re.sub(r"\([^)]*\)", " ", name).split())


def _norm(name: str) -> list[str]:
    """Lowercase ASCII name parts, without suffixes like "Jr." or "III"
    (profiles usually leave them out). A hyphenated part stays one
    part ("Safavi-Naeini" -> "safavinaeini"), so "Hernandez-Reynoso" != "Reynoso"."""
    text = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    parts = [re.sub(r"[^a-z]", "", w) for w in re.split(r"[\s.,]+", text.lower())]
    parts = [p for p in parts if p]
    while len(parts) > 1 and parts[-1] in _SUFFIXES:
        parts.pop()
    return parts


def names_match(candidate: str, listed: str) -> bool:
    """Same last name, and first names agree (a full first name, a nickname of it,
    or a matching initial).

    "Michael I. Jordan" and "M. Jordan" match "Michael Jordan"; "Mark Jordan" does not.
    """
    c, ls = _norm(candidate), _norm(listed)
    if not c or not ls or c[-1] != ls[-1]:
        return False
    cf, lf = c[0], ls[0]
    if len(cf) == 1 or len(lf) == 1:
        return cf[0] == lf[0]
    return _NICKNAMES.get(cf, cf) == _NICKNAMES.get(lf, lf)
