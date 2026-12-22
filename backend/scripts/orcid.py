"""Where does a researcher say they work now? (ORCID public API, no key needed.)

About 60% of matched professors list a current job in ORCID, and when they do it
agreed with the university's own pages in every case we checked (Dec 2026).
ORCID's public API is free for non-commercial use: if the app ever earns money,
this needs ORCID's paid Member API instead.
"""

import time

import requests

API = "https://pub.orcid.org/v3.0"


def current_employers(orcid: str) -> list[str] | None:
    """Names of organizations with an employment that has no end date.

    [] when none are listed, None when ORCID couldn't be reached.
    """
    orcid_id = orcid.rsplit("/", 1)[-1]
    for attempt in range(3):
        try:
            resp = requests.get(
                f"{API}/{orcid_id}/employments",
                headers={"Accept": "application/json"},
                timeout=30,
            )
        except requests.RequestException:
            resp = None
        if resp is not None and resp.status_code == 200:
            return parse_current(resp.json())
        if resp is not None and resp.status_code == 404:
            return []
        time.sleep(2 ** (attempt + 1))
    return None


def parse_current(data: dict) -> list[str]:
    names = []
    for group in data.get("affiliation-group") or []:
        for summary in group.get("summaries") or []:
            job = summary.get("employment-summary") or {}
            org = (job.get("organization") or {}).get("name")
            if org and not job.get("end-date"):
                names.append(org)
    return names
