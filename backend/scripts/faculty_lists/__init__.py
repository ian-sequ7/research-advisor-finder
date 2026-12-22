"""Faculty name lists by school/department, used by scripts/fetch_faculty.py."""


def merge_lists(*dicts: dict[str, list[str]]) -> dict[str, list[str]]:
    """Combine {department: [names]} maps. Lists under the same key are joined, keeping
    first-seen order and dropping repeats; dict.update would silently replace them."""
    merged: dict[str, list[str]] = {}
    for d in dicts:
        for key, names in d.items():
            current = merged.setdefault(key, [])
            current.extend(n for n in names if n not in current)
    return merged
