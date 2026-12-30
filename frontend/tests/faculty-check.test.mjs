// Run with: node --test "tests/**/*.test.mjs"
import { test } from "node:test";
import assert from "node:assert/strict";
import {
  checkedMonth,
  getCheckLabel,
  profileLinks,
  reportUrl,
} from "../lib/faculty-check.ts";

const base = { id: 7, name: "Ada Lovelace" };

test("checked date is shown as month and year in UTC", () => {
  assert.equal(checkedMonth("2026-12-22T03:33:11.580759"), "Dec 2026");
  assert.equal(checkedMonth("2027-01-01T00:30:00Z"), "Jan 2027");
  assert.equal(checkedMonth(null), null);
  assert.equal(checkedMonth("not a date"), null);
});

test("label names the source and the check date", () => {
  const at = "2026-12-22T03:33:11";
  assert.equal(
    getCheckLabel({
      ...base,
      status: "active",
      status_source: "orcid",
      checked_at: at,
    }).text,
    "Confirmed via ORCID · Dec 2026",
  );
  assert.equal(
    getCheckLabel({
      ...base,
      status: "active",
      status_source: "papers",
      checked_at: at,
    }).text,
    "Confirmed via recent papers · Dec 2026",
  );
  assert.equal(
    getCheckLabel({ ...base, status: "unresolved", checked_at: at }).tone,
    "warn",
  );
  assert.equal(
    getCheckLabel({ ...base, status: "moved", status_note: "ORCID lists X" })
      .hint,
    "ORCID lists X",
  );
  assert.equal(getCheckLabel(base).text, "Not checked yet");
});

test("profile links: full or bare ORCID, OpenAlex, homepage", () => {
  const links = profileLinks({
    ...base,
    homepage: "https://example.edu/~ada",
    orcid: "https://orcid.org/0000-0001-8935-817X",
    openalex_id: "A5049812527",
  });
  assert.deepEqual(
    links.map((l) => l.label),
    ["Homepage", "ORCID", "OpenAlex"],
  );
  assert.equal(
    profileLinks({ ...base, orcid: "0000-0001-8935-817X" })[0].href,
    "https://orcid.org/0000-0001-8935-817X",
  );
});

test("links from stored data must be http(s)", () => {
  const links = profileLinks({
    ...base,
    homepage: "javascript:alert(1)",
    orcid: "javascript:alert(1)",
    openalex_id: "A1; drop",
    semantic_scholar_id: "abc",
  });
  assert.deepEqual(links, []);
});

test("report link opens the Google Form with name and school filled in", () => {
  const url = new URL(reportUrl({ ...base, affiliation: "UCSB Physics" }));
  assert.equal(url.hostname, "docs.google.com");
  assert.equal(url.searchParams.get("entry.1316899801"), "Ada Lovelace");
  assert.equal(url.searchParams.get("entry.829236886"), "UCSB Physics (listing #7)");
  assert.equal(url.searchParams.get("usp"), "pp_url");
  // odd characters stay intact
  const odd = new URL(reportUrl({ id: 1, name: "José O'Brien & Co", affiliation: null }));
  assert.equal(odd.searchParams.get("entry.1316899801"), "José O'Brien & Co");
  assert.equal(odd.searchParams.get("entry.829236886"), "Unknown school (listing #1)");
});
