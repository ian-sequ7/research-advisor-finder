"""Fix faculty rows with OpenAlex (who they are, their papers) and ORCID (where they work).

Prints what it would change. Nothing is written without --apply.

    python scripts/refresh_faculty.py suspects --limit 50 --sample   # preview 50 random rows
    python scripts/refresh_faculty.py suspects --apply --limit 20     # fix 20 rows
    python scripts/refresh_faculty.py harvard --apply                 # add missing Harvard faculty
    python scripts/refresh_faculty.py missing --apply                 # add missing faculty, all schools
    python scripts/refresh_faculty.py pennstate --apply               # remove Penn State
    python scripts/refresh_faculty.py good --limit 100 --sample       # preview the other rows
    python scripts/refresh_faculty.py counts --apply                  # recount papers of checked rows

"suspects" are rows that look like a fragment of a profile or the wrong person
(h-index < 5 and fewer than 10 papers). Each run skips rows it already checked, so
running it again carries on where the last run stopped (for example after the daily
OpenAlex budget runs out).

For each row it decides a status:
  active       the professor's school is confirmed (ORCID or most recent papers)
  unconfirmed  found the person, but couldn't confirm they're still at the school
  moved        ORCID and their recent papers both point somewhere else
  unresolved   couldn't find this person at this school (row left as it was)
A "moved" row only gets the flag: its data is left alone, because a profile whose
recent papers are all elsewhere may just as well be a different person.
A row that turns out to be someone already in the database is deleted as a duplicate.

"good" checks every other row the same way, with one extra test: the OpenAlex
profile must share at least one paper title with the papers we already have, or
be confirmed at the school (then our old papers were someone else's). Otherwise
the sources disagree about who this is, so the row only gets a review note and
keeps its data. A good row is deleted only when it is the same professor listed
twice: same school, same name, and the other row already holds this OpenAlex
profile (e.g. "L. Kaelbling", MIT CS, next to the checked "Leslie Kaelbling", MIT).
"""

import argparse
import datetime as dt
import json
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [_HERE, os.path.dirname(_HERE)]  # scripts/ and backend/ (for app.*)

import openalex as oa  # noqa: E402
import orcid  # noqa: E402
from names import clean_name, names_match  # noqa: E402
from schools import institution_ids, names_school  # noqa: E402

RECENT_YEARS = 3  # "recent papers" = this year and the two before
MIN_RECENT = 3  # fewer recent papers than this can't tell us where someone works
EMBED_MODEL = "text-embedding-3-small"


# ---------- deciding (no database, no network: tested in tests/test_refresh.py)


def decide_status(orcid_jobs: list[str] | None, recent: tuple[int, int], label: str):
    """(status, source, note) from ORCID's current jobs and recent papers at the school.

    ORCID wins when it names the school. When ORCID names somewhere else we still
    trust the papers if most recent ones list the school: people often list only a
    hospital or institute in ORCID (Broad, HHMI).
    """
    at_school, total = recent
    share = at_school / total if total else 0
    if orcid_jobs and any(names_school(job, label) for job in orcid_jobs):
        return "active", "orcid", None
    if total >= MIN_RECENT and share >= 0.5:
        return "active", "papers", None
    if orcid_jobs:
        return "moved", "orcid", f"ORCID: {orcid_jobs[0]}"[:255]
    if total >= MIN_RECENT and at_school == 0:
        return "moved", "papers", f"none of {total} recent papers list this school"
    return "unconfirmed", "papers", None


def _norm_title(t: str) -> str:
    return "".join(ch for ch in (t or "").lower() if ch.isalnum())


def title_overlap(stored: list[str], openalex: list[str]) -> int:
    """How many stored paper titles also appear among the OpenAlex profile's titles."""
    theirs = {_norm_title(t) for t in openalex if len(_norm_title(t)) >= 15}
    return sum(1 for t in stored if _norm_title(t) in theirs)


def _one_person(stored: str, pool) -> str | None:
    """The longest list spelling that fits, when every fit is the same person
    ("Christopher D. Manning" and "Christopher Manning"). None if none or two people."""
    hits = sorted({n for n in pool if names_match(stored, n)}, key=len, reverse=True)
    if hits and all(names_match(hits[0], h) for h in hits[1:]):
        return hits[0]
    return None


def listed_twice(name: str, label: str | None, other) -> bool:
    """Is `other` (a row already holding this OpenAlex profile) the same professor,
    listed again under another list of the same school?"""
    same_school = set(institution_ids(label)) & set(institution_ids(other.affiliation))
    return bool(same_school) and names_match(other.name, name)


def listed_name(stored: str, label_names, school_names=()) -> str | None:
    """The faculty-list spelling of a stored name ("J. Hoffmann" -> "Jan Hoffmann").

    Looks in the row's own list first. A full stored name that fits nobody there is
    kept as it is. Initials that fit nobody there are looked up in every list of
    the same school (old rows say just "MIT" or "Stanford")."""
    hit = _one_person(stored, label_names)
    if hit:
        return hit
    if any(names_match(stored, n) for n in label_names):
        return None  # two different people in its own list fit
    if _full_first_name(stored):
        return stored
    return _one_person(stored, school_names)


def _full_first_name(name: str) -> bool:
    first = name.split()[0].rstrip(".") if name.split() else ""
    return len(first) > 1


def same_person_elsewhere(name: str, row, others) -> object | None:
    """Another row for this person at the same school (a duplicate listing, e.g.
    "Leslie Kaelbling" under both "MIT" and "MIT CS").

    Both names need a full first name: "J. Wang" and "Jing Wang" at one school may
    well be two people, so we never call that a duplicate.
    """
    if not _full_first_name(name):
        return None
    ids = set(institution_ids(row.affiliation))
    for o in others:
        if (
            o.id != row.id
            and _full_first_name(o.name)
            and names_match(o.name, name)
            and ids & set(institution_ids(o.affiliation))
        ):
            return o
    return None


# ---------- doing


def _lists() -> dict[str, list[str]]:
    # imported here: fetch_faculty loads .env and the Semantic Scholar code on import
    from fetch_faculty import FACULTY_BY_SCHOOL

    return FACULTY_BY_SCHOOL


def _embedder():
    from openai import OpenAI

    client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"), timeout=60)

    def embed(texts: list[str]) -> list[list[float]]:
        if not texts:
            return []
        resp = client.embeddings.create(input=texts, model=EMBED_MODEL)
        return [d.embedding for d in resp.data]

    return embed


def lookup(name: str, label: str) -> dict:
    """Everything OpenAlex and ORCID say about one listed person. No database."""
    ids = institution_ids(label)
    author = oa.find_author(name, ids)
    parts = name.split()
    if not author and len(parts) == 2:
        # stored surname-first ("Jia Haotian"): try the other order once
        name = f"{parts[1]} {parts[0]}"
        author = oa.find_author(name, ids)
        if not author:
            name = " ".join(parts)
    loose = False
    if not author:
        # odd spellings ("Dan Zhuo" for Danyang, "S. Nader" for Nader Sehatbakhsh):
        # search the school by surname and take the OpenAlex spelling of the name
        author = oa.find_author_loosely(name, ids)
        if author:
            name, loose = author["display_name"], True
    if not author:
        return {"found": False}
    since = dt.date.today().year - (RECENT_YEARS - 1)
    recent = oa.recent_papers_at(author["id"], ids, since)
    jobs = orcid.current_employers(author["orcid"]) if author.get("orcid") else None
    status, source, note = decide_status(jobs, recent, label)
    if status == "moved" and (
        author.get("namesakes") or oa.at_school_last(author, ids)
    ):
        # a shared name may be the wrong person, and OpenAlex sometimes merges two
        # people into one profile: only hide someone when we're sure they left
        status = "unconfirmed"
    if loose and status != "active":
        # a looser name fit is only trusted when ORCID or their recent papers put
        # them at this school; otherwise it may be a different person
        return {"found": False, "why": f"loose match {name} not confirmed at school"}
    return {
        "found": True,
        "name": name,
        "author": author,
        "recent": recent,
        "orcid_jobs": jobs,
        "status": status,
        "source": source,
        "note": note,
        "loose": loose,  # found by the looser name match: worth a second look
    }


def _write_profile(db, row, info: dict, name: str, embed):
    """Point a faculty row at the OpenAlex author: stats, status, papers, embeddings."""
    from embed_faculty import build_faculty_text
    from embed_papers import build_paper_text
    from app.models import Paper

    author = info["author"]
    row.name = name
    row.openalex_id = oa.short_id(author["id"])
    row.orcid = author.get("orcid")
    row.semantic_scholar_id = None  # the old Semantic Scholar profile was the wrong one
    row.h_index = (author.get("summary_stats") or {}).get("h_index")
    row.citation_count = author.get("cited_by_count")
    row.paper_count = oa.paper_count(author["id"]) or author.get("works_count")
    row.status, row.status_source, row.status_note = (
        info["status"],
        info["source"],
        info["note"],
    )
    row.checked_at = dt.datetime.now(dt.UTC).replace(tzinfo=None)
    row.research_tags = None  # came from the old papers; populate_tags.py refills them
    db.flush()

    db.query(Paper).filter(Paper.faculty_id == row.id).delete()
    papers = [Paper(faculty_id=row.id, **p) for p in oa.top_works(author["id"])]
    db.add_all(papers)
    db.flush()

    # same texts as embed_papers.py / embed_faculty.py, one API call each
    with_abstract = [p for p in papers if p.abstract]
    for p, vec in zip(
        with_abstract, embed([build_paper_text(p) for p in with_abstract])
    ):
        p.embedding = vec
    top10 = sorted(papers, key=lambda p: p.citation_count or 0, reverse=True)[:10]
    row.embedding = embed([build_faculty_text(row, top10)])[0]


def run_rows(db, args, report):
    """suspects: rows that look broken. good: all the others (deleted only when listed twice)."""
    from app.models import Faculty, Paper
    from sqlalchemy import func

    lists = _lists()
    is_suspect = (func.coalesce(Faculty.h_index, 0) < 5) & (
        func.coalesce(Faculty.paper_count, 0) < 10
    )
    good_mode = args.what == "good"
    q = db.query(Faculty).filter(
        ~is_suspect if good_mode else is_suspect,
        Faculty.checked_at.is_(None),
    )
    if args.ids:
        q = q.filter(Faculty.id.in_([int(i) for i in args.ids.split(",")]))
    q = q.order_by(func.random() if args.sample else Faculty.id)
    rows = q.limit(args.limit).all() if args.limit else q.all()
    # plain (id, name, affiliation) rows, not live objects: another copy of the job
    # may delete one of them while this pass runs, and a live object would crash
    good = (
        []
        if good_mode
        else db.query(Faculty.id, Faculty.name, Faculty.affiliation)
        .filter(~is_suspect)
        .all()
    )
    by_school: dict[str, list[str]] = {}  # OpenAlex school id -> names in all its lists
    for label, names in lists.items():
        for i in institution_ids(label):
            by_school.setdefault(i, []).extend(names)
    embed = _embedder() if args.apply else None
    print(f"{len(rows)} {args.what} rows to check")

    for row in rows:
        if oa.spent_usd >= args.budget:
            print(f"Stopping: spent ${oa.spent_usd:.3f} of the ${args.budget} budget")
            break
        entry = {
            "id": row.id,
            "label": row.affiliation,
            "stored": row.name,
            "before": f"{row.h_index}/{row.paper_count}",
        }

        school_names = [
            n for i in institution_ids(row.affiliation) for n in by_school.get(i, [])
        ]
        name = listed_name(row.name, lists.get(row.affiliation, []), school_names)
        from_initials = False
        if not name and institution_ids(row.affiliation):
            # no list has the full name: let OpenAlex find it from the initials
            name, from_initials = clean_name(row.name), True
        dup = same_person_elsewhere(name, row, good) if name and not good_mode else None
        if dup:
            entry.update(
                action="delete-duplicate",
                of=f"{dup.name} ({dup.affiliation}) #{dup.id}",
            )
        elif not institution_ids(row.affiliation) or not name:
            entry.update(
                action="unresolved", why="no school" if name else "no full name"
            )
        else:
            info = lookup(name, row.affiliation)
            if not info["found"]:
                why = info.get("why", "not found at school")
                entry.update(action="unresolved", why=why, name=name)
            else:
                a = info["author"]
                name = a["display_name"] if from_initials else info["name"]
                if info["loose"]:
                    entry["loose"] = True
                overlap = None
                if good_mode:
                    stored = [
                        p.title
                        for p in db.query(Paper.title).filter(
                            Paper.faculty_id == row.id
                        )
                    ]
                    overlap = title_overlap(stored, oa.work_titles(a["id"]))
                    entry["overlap"] = f"{overlap}/{len(stored)}"
                taken = (
                    db.query(Faculty)
                    .filter(
                        Faculty.openalex_id == oa.short_id(a["id"]),
                        Faculty.id != row.id,
                    )
                    .first()
                )
                if good_mode and overlap == 0 and info["status"] != "active":
                    # no shared papers: fine if ORCID or recent papers confirm them at
                    # the school (our old papers were someone else's), otherwise ask
                    entry.update(
                        action="review",
                        why="OpenAlex profile shares no papers with ours",
                        name=name,
                        after=f"{(a.get('summary_stats') or {}).get('h_index')}/{a.get('works_count')}",
                        status=info["status"],
                        source=info["source"],
                    )
                elif good_mode and taken and listed_twice(name, row.affiliation, taken):
                    # one professor on two lists of the school: keep the checked row
                    entry.update(
                        action="delete-duplicate",
                        of=f"{taken.name} ({taken.affiliation}) #{taken.id}",
                    )
                elif good_mode and taken:
                    entry.update(
                        action="review",
                        why=f"same OpenAlex person as #{taken.id} {taken.name} ({taken.affiliation})",
                        name=name,
                    )
                elif info["status"] == "moved":
                    # a real move or the wrong person: either way, don't copy this
                    # profile's papers onto the row, just flag it
                    entry.update(
                        action="mark-moved",
                        name=name,
                        note=info["note"],
                        recent=info["recent"],
                    )
                elif not good_mode and (a.get("works_count") or 0) <= (
                    row.paper_count or 0
                ):
                    entry.update(
                        action="unresolved",
                        why="OpenAlex profile is no bigger",
                        name=name,
                    )
                elif taken and from_initials:
                    # "D. Fox" may be a different D. Fox from the one we have
                    entry.update(
                        action="unresolved",
                        why=f"initials fit #{taken.id} {taken.name}, already listed",
                        name=name,
                    )
                elif taken:
                    entry.update(
                        action="delete-duplicate",
                        of=f"{taken.name} ({taken.affiliation}) #{taken.id}",
                    )
                else:
                    entry.update(
                        action="update",
                        name=name,
                        after=f"{(a.get('summary_stats') or {}).get('h_index')}/{a.get('works_count')}",
                        status=info["status"],
                        source=info["source"],
                        note=info["note"],
                        recent=info["recent"],
                    )
                    if args.apply:
                        _write_profile(db, row, info, name, embed)

        if args.apply:
            if entry["action"] == "delete-duplicate":
                db.query(Paper).filter(Paper.faculty_id == row.id).delete()
                db.delete(row)
            elif entry["action"] == "mark-moved":
                row.status, row.status_source = "moved", info["source"]
                row.status_note = info["note"]
                row.checked_at = dt.datetime.now(dt.UTC).replace(tzinfo=None)
            elif entry["action"] == "unresolved":
                # a good row we just couldn't find keeps showing, as unconfirmed
                row.status = "unconfirmed" if good_mode else "unresolved"
                row.status_source = "openalex"
                row.status_note = entry.get("why", "")[:255]
                row.checked_at = dt.datetime.now(dt.UTC).replace(tzinfo=None)
            elif entry["action"] == "review":
                row.status, row.status_source = "unconfirmed", "openalex"
                row.status_note = entry["why"][:255]
                row.checked_at = dt.datetime.now(dt.UTC).replace(tzinfo=None)
            db.commit()
        report(entry)


def _already_reported(path: str) -> set[tuple[str, str]]:
    """(label, listed name) pairs an earlier run already logged, so a run that
    restarts after the daily budget runs out doesn't look them up again."""
    done = set()
    if path and os.path.exists(path):
        for line in open(path):
            try:
                e = json.loads(line)
            except ValueError:
                continue
            if "listed" in e:
                done.add((e.get("label"), e["listed"]))
    return done


def _in_app(in_app: list[str], name: str) -> bool:
    """Is this person already in the app at the school? Old rows are often
    stored surname-first ("He Kai-ming" for Kaiming He), so try both orders."""
    for n in in_app:
        parts = n.split()
        flipped = f"{parts[1]} {parts[0]}" if len(parts) == 2 else n
        if names_match(n, name) or names_match(flipped, name):
            return True
    return False


def _listed_or_found(listed: str, info: dict) -> str:
    """Department lists have names in the right order ("Philip Lubin"); keep them.
    Only a loose match (an odd spelling on the list) takes the OpenAlex spelling."""
    return info["name"] if info.get("loose") else clean_name(listed)


def run_missing(db, args, report):
    """Add listed faculty who never made it into the app (the first build used
    Semantic Scholar, which couldn't find about 15% of the names on our lists)."""
    from app.models import Faculty

    lists = _lists()
    labels = [
        lab
        for lab in lists
        if args.what == "missing" or lab.lower().startswith("harvard")
    ]
    tried = _already_reported(args.report)
    by_school: dict[str, list[str]] = {}  # OpenAlex school id -> names in the app
    for f in db.query(Faculty.name, Faculty.affiliation):
        for i in institution_ids(f.affiliation):
            by_school.setdefault(i, []).append(f.name)
    embed = _embedder() if args.apply else None
    done = 0
    for label in labels:
        in_app = [n for i in institution_ids(label) for n in by_school.get(i, [])]
        for name in lists[label]:
            if (label, name) in tried:
                continue
            if args.limit and done >= args.limit:
                return
            if oa.spent_usd >= args.budget:
                print(
                    f"Stopping: spent ${oa.spent_usd:.3f} of the ${args.budget} budget"
                )
                return
            if _in_app(in_app, name):
                continue  # already in the app at this school (under any list)
            done += 1
            entry = {"label": label, "listed": name}
            info = lookup(name, label)
            if not info["found"]:
                report(
                    {
                        **entry,
                        "action": "skip",
                        "why": info.get("why", "not found at school"),
                    }
                )
                continue
            a = info["author"]
            if _in_app(in_app, a["display_name"]):
                # "Nathan Hendren" on the list, "Nathaniel Hendren" in the app
                why = f"already in app as {a['display_name']} (not checked yet)"
                report({**entry, "action": "skip", "why": why})
                continue
            taken = (
                db.query(Faculty)
                .filter(Faculty.openalex_id == oa.short_id(a["id"]))
                .first()
            )
            if info["status"] == "moved":
                report({**entry, "action": "skip", "why": f"moved ({info['note']})"})
                continue
            if taken:
                report(
                    {
                        **entry,
                        "action": "skip",
                        "why": f"already in app as {taken.name} ({taken.affiliation})",
                    }
                )
                continue
            report(
                {
                    **entry,
                    "action": "add",
                    "name": _listed_or_found(name, info),
                    "after": f"{(a.get('summary_stats') or {}).get('h_index')}/{a.get('works_count')}",
                    "status": info["status"],
                    "source": info["source"],
                    "note": info["note"],
                }
            )
            if args.apply:
                row = Faculty(name=_listed_or_found(name, info), affiliation=label)
                db.add(row)
                db.flush()
                _write_profile(db, row, info, row.name, embed)
                db.commit()
                for i in institution_ids(label):
                    by_school.setdefault(i, []).append(row.name)


def run_counts(db, args, report):
    """Recount papers for rows already matched to OpenAlex, counting only real
    publications (rows checked before this rule got OpenAlex's works_count)."""
    from app.models import Faculty

    q = db.query(Faculty).filter(Faculty.openalex_id.isnot(None))
    if args.ids:
        q = q.filter(Faculty.id.in_([int(i) for i in args.ids.split(",")]))
    rows = q.order_by(Faculty.id).all()
    if args.limit:
        rows = rows[: args.limit]
    for row in rows:
        if oa.spent_usd >= args.budget:
            print(f"Stopping: spent ${oa.spent_usd:.3f} of the ${args.budget} budget")
            break
        n = oa.paper_count(row.openalex_id)
        if n is None or n == row.paper_count:
            continue
        report(
            {
                "id": row.id,
                "stored": row.name,
                "action": "recount",
                "before": row.paper_count,
                "after": n,
            }
        )
        if args.apply:
            row.paper_count = n
            db.commit()


def run_pennstate(db, args, report):
    from app.models import Faculty, Paper

    rows = (
        db.query(Faculty)
        .filter(Faculty.affiliation == "Penn State Materials Science")
        .all()
    )
    for row in rows:
        report(
            {
                "id": row.id,
                "label": row.affiliation,
                "stored": row.name,
                "action": "delete",
            }
        )
        if args.apply:
            db.query(Paper).filter(Paper.faculty_id == row.id).delete()
            db.delete(row)
    if args.apply:
        db.commit()


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "what",
        choices=["suspects", "good", "harvard", "missing", "counts", "pennstate"],
    )
    parser.add_argument(
        "--apply", action="store_true", help="write changes (default: just show them)"
    )
    parser.add_argument(
        "--limit", type=int, default=0, help="at most this many rows (0 = all)"
    )
    parser.add_argument(
        "--sample", action="store_true", help="random rows instead of in order"
    )
    parser.add_argument(
        "--ids", default="", help="only these faculty ids, e.g. 12,40,77"
    )
    parser.add_argument(
        "--budget",
        type=float,
        default=0.9,
        help="stop after this many OpenAlex dollars",
    )
    parser.add_argument(
        "--report", default="", help="also write one JSON line per row to this file"
    )
    args = parser.parse_args()

    from app.database import SessionLocal

    out = open(args.report, "a") if args.report else None
    counts: dict[str, int] = {}

    def report(entry: dict):
        counts[entry["action"]] = counts.get(entry["action"], 0) + 1
        print(json.dumps(entry, ensure_ascii=False))
        if out:
            out.write(json.dumps(entry, ensure_ascii=False) + "\n")
            out.flush()

    print("APPLYING CHANGES" if args.apply else "DRY RUN: nothing will be written")
    db = SessionLocal()
    try:
        {
            "suspects": run_rows,
            "good": run_rows,
            "harvard": run_missing,
            "missing": run_missing,
            "counts": run_counts,
            "pennstate": run_pennstate,
        }[args.what](db, args, report)
    except oa.OutOfBudget as e:
        print(
            f"Stopping: OpenAlex daily budget used up ({e}). Run again after it resets."
        )
    finally:
        db.rollback()  # a dry run never commits; an applied run committed row by row
        db.close()
        if out:
            out.close()
    print("SUMMARY", json.dumps(counts), f"openalex_spent_usd={oa.spent_usd:.4f}")


if __name__ == "__main__":
    main()
