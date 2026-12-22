// Cosine similarity (0-1). Measured on prod data: real queries top out at 0.45-0.61,
// nonsense queries at 0.26-0.30, so a top score under MEDIUM means "no strong match".
export const MATCH_THRESHOLDS = {
  HIGH: 0.5,
  MEDIUM: 0.35,
} as const;

export const H_INDEX_THRESHOLDS = {
  MID: 30,
  SENIOR: 60,
} as const;

export function isWeakMatchSet(results: { similarity: number }[]): boolean {
  if (results.length === 0) return false;
  return (
    Math.max(...results.map((r) => r.similarity)) < MATCH_THRESHOLDS.MEDIUM
  );
}

export function getMatchColor(similarity: number): string {
  if (similarity > MATCH_THRESHOLDS.HIGH) {
    return "bg-green-100 text-green-800";
  }
  if (similarity > MATCH_THRESHOLDS.MEDIUM) {
    return "bg-yellow-100 text-yellow-800";
  }
  return "bg-slate-100 text-slate-800";
}

// Many stored Semantic Scholar profiles are fragments of the real author (prod, Dec 2026:
// 4,248 of 11,691 rows have h < 5 and fewer than 10 papers), so don't label them.
export function isLowConfidence(faculty: {
  h_index: number | null;
  paper_count: number | null;
}): boolean {
  return (faculty.h_index ?? 0) < 5 && (faculty.paper_count ?? 0) < 10;
}

// h-index is only a rough career-stage signal (it varies a lot by field), and some
// stored profiles are partial, so the badge is hidden when the profile is low-confidence.
export function getFacultyBadge(
  hIndex: number | null | undefined,
  lowConfidence = false,
): { label: string; className: string } | null {
  if (hIndex === null || hIndex === undefined || lowConfidence) {
    return null;
  }
  if (hIndex >= H_INDEX_THRESHOLDS.SENIOR) {
    return { label: "Senior", className: "bg-green-100 text-green-800" };
  }
  if (hIndex >= H_INDEX_THRESHOLDS.MID) {
    return { label: "Mid career", className: "bg-yellow-100 text-yellow-800" };
  }
  return { label: "Early career", className: "bg-orange-100 text-orange-800" };
}
