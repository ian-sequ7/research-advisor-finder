import { ExternalLink, Flag } from "lucide-react";
import {
  CheckedFaculty,
  getCheckLabel,
  profileLinks,
  reportUrl,
} from "@/lib/faculty-check";

const TONE_CLASS = {
  ok: "text-green-700",
  warn: "text-amber-700",
  muted: "text-muted-foreground",
} as const;

// "Confirmed via ORCID · Dec 2026" line under the affiliation
export function CheckStatus({ faculty }: { faculty: CheckedFaculty }) {
  const label = getCheckLabel(faculty);
  return (
    <p className={`text-xs mt-1 ${TONE_CLASS[label.tone]}`} title={label.hint}>
      {label.text}
      {faculty.status === "moved" && faculty.status_note && (
        <span className="text-muted-foreground"> ({faculty.status_note})</span>
      )}
    </p>
  );
}

// Profile links plus a "report outdated info" link
export function FacultyLinks({ faculty }: { faculty: CheckedFaculty }) {
  const link =
    "text-primary hover:underline inline-flex items-center gap-1 min-h-11 sm:min-h-0";
  return (
    <div className="flex flex-wrap gap-x-4 gap-y-1 text-sm">
      {profileLinks(faculty).map((l) => (
        <a
          key={l.label}
          href={l.href}
          target="_blank"
          rel="noopener noreferrer"
          className={link}
        >
          {l.label} <ExternalLink className="h-3 w-3" />
        </a>
      ))}
      <a
        href={reportUrl(faculty)}
        target="_blank"
        rel="noopener noreferrer"
        className="text-muted-foreground hover:underline inline-flex items-center gap-1 min-h-11 sm:min-h-0"
      >
        <Flag className="h-3 w-3" /> Report outdated info
      </a>
    </div>
  );
}
