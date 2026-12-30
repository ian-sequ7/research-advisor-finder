// What the OpenAlex/ORCID check (backend/scripts/refresh_faculty.py) found for a
// professor, turned into a short label and profile links for the result cards.
// No guarantees: the label says where the info came from and when it was checked.

export interface CheckedFaculty {
  id: number;
  name: string;
  affiliation?: string | null;
  homepage?: string | null;
  openalex_id?: string | null;
  orcid?: string | null;
  semantic_scholar_id?: string | null;
  status?: string | null;
  status_source?: string | null;
  status_note?: string | null;
  checked_at?: string | null;
}

export type CheckTone = "ok" | "warn" | "muted";

export interface CheckLabel {
  text: string;
  tone: CheckTone;
  hint: string;
}

// Google Form for reports; the two entry ids are its "professor" and "school" questions
const REPORT_FORM =
  "https://docs.google.com/forms/d/e/1FAIpQLSd_B4OvTSlaE3rqfeCoNgm0vrdwhxKpgnuhaQEz0fG2RRKkjQ/viewform";

// "2026-12-22T03:33:11" (stored in UTC, no zone) -> "Dec 2026"
export function checkedMonth(checkedAt?: string | null): string | null {
  if (!checkedAt) return null;
  const iso = /[zZ]|[+-]\d\d:\d\d$/.test(checkedAt)
    ? checkedAt
    : checkedAt + "Z";
  const d = new Date(iso);
  if (Number.isNaN(d.getTime())) return null;
  return d.toLocaleDateString("en-US", {
    month: "short",
    year: "numeric",
    timeZone: "UTC",
  });
}

export function getCheckLabel(f: CheckedFaculty): CheckLabel {
  const when = checkedMonth(f.checked_at);
  const dated = (text: string) => (when ? `${text} · ${when}` : text);

  switch (f.status) {
    case "active":
      return f.status_source === "orcid"
        ? {
            text: dated("Confirmed via ORCID"),
            tone: "ok",
            hint: "Their ORCID record lists this school.",
          }
        : {
            text: dated("Confirmed via recent papers"),
            tone: "ok",
            hint: "Most of their papers from the last 3 years list this school.",
          };
    case "unconfirmed":
      return {
        text: dated("Current school not confirmed"),
        tone: "muted",
        hint: "We found their research profile but couldn't confirm they are still at this school.",
      };
    case "moved":
      return {
        text: dated("May have moved"),
        tone: "warn",
        hint: f.status_note || "Their recent record points to another school.",
      };
    case "unresolved":
      return {
        text: dated("Not verified"),
        tone: "warn",
        hint: "We couldn't match this name to a research profile, so the papers shown may not be theirs.",
      };
    default:
      return {
        text: "Not checked yet",
        tone: "muted",
        hint: "This listing hasn't been checked against OpenAlex or ORCID yet.",
      };
  }
}

// Only http(s) links from stored data; anything else is dropped.
function safeUrl(url?: string | null): string | null {
  if (!url) return null;
  return /^https?:\/\//i.test(url.trim()) ? url.trim() : null;
}

export function profileLinks(
  f: CheckedFaculty,
): { label: string; href: string }[] {
  const links: { label: string; href: string }[] = [];
  const home = safeUrl(f.homepage);
  if (home) links.push({ label: "Homepage", href: home });

  if (f.orcid) {
    const orcid = /^\d{4}-\d{4}-\d{4}-\d{3}[\dX]$/.test(f.orcid)
      ? `https://orcid.org/${f.orcid}`
      : safeUrl(f.orcid);
    if (orcid) links.push({ label: "ORCID", href: orcid });
  }
  if (f.openalex_id && /^A\d+$/.test(f.openalex_id)) {
    links.push({
      label: "OpenAlex",
      href: `https://openalex.org/authors/${f.openalex_id}`,
    });
  }
  if (f.semantic_scholar_id && /^\d+$/.test(f.semantic_scholar_id)) {
    links.push({
      label: "Semantic Scholar",
      href: `https://www.semanticscholar.org/author/${f.semantic_scholar_id}`,
    });
  }
  return links;
}

export function reportUrl(f: CheckedFaculty): string {
  // the listing number lets us find the exact row
  const school = `${f.affiliation || "Unknown school"} (listing #${f.id})`;
  const params = new URLSearchParams({
    usp: "pp_url",
    "entry.1316899801": f.name,
    "entry.829236886": school,
  });
  return `${REPORT_FORM}?${params}`;
}
