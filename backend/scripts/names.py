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
    "becky": "rebecca",
    "ben": "benjamin",
    "beth": "elizabeth",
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
    "jen": "jennifer",
    "jenny": "jennifer",
    "jim": "james",
    "joe": "joseph",
    "jon": "jonathan",
    "josh": "joshua",
    "katie": "katherine",
    "ken": "kenneth",
    "kate": "katherine",
    "liz": "elizabeth",
    "matt": "matthew",
    "mike": "michael",
    "nick": "nicholas",
    "nate": "nathan",
    "pat": "patrick",
    "rich": "richard",
    "rick": "richard",
    "rob": "robert",
    "ron": "ronald",
    "sam": "samuel",
    "steve": "steven",
    "sue": "susan",
    "tom": "thomas",
    "tony": "anthony",
    "will": "william",
    "zach": "zachary",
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


def names_loosely_match(candidate: str, listed: str) -> bool:
    """A second, looser check for names our lists store oddly. Only used after the
    normal search finds nobody, and only among people at the listed school.

    "S. Nader" fits "Nader Sehatbakhsh" (initial of the surname, then the first name),
    "J. P. Dourish" fits "Paul Dourish" (goes by the middle name),
    "Dan Zhuo" fits "Danyang Zhuo" and "Vineeta Goyal" fits "Vineet Goyal" (one first
    name starts with the other, at least 3 letters). A bare initial never fits a full
    first name here: "S. Chen" could be anyone named Chen at the school.
    """
    c, ls = _norm(candidate), _norm(listed)
    if len(c) < 2 or len(ls) < 2:
        return False
    if len(c[0]) == 1 and len(ls[0]) > 1:
        # "S. Chen" says too little about "Sally Chen" once we search a whole school
        return False
    if names_match(candidate, listed):
        return True
    if len(ls) == 2 and len(ls[0]) == 1 and len(ls[1]) > 1:
        if c[0] == ls[1] and c[-1].startswith(ls[0]):
            return True
    if c[-1] != ls[-1]:
        return False
    given, cf = ls[:-1], c[0]
    if all(len(g) == 1 for g in given):
        return cf[0] in given
    short, long = sorted((cf, given[0]), key=len)
    return len(short) >= 3 and long.startswith(short)
