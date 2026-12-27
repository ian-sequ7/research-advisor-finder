"use client";

import { Label } from "@/components/ui/label";
import { Slider } from "@/components/ui/slider";

const UNIVERSITIES = [
  "MIT",
  "Stanford",
  "Berkeley",
  "CMU",
  "Caltech",
  "Princeton",
  "Harvard",
  "Yale",
  "Columbia",
  "Cornell",
  "UChicago",
  "Northwestern",
  "Duke",
  "UPenn",
  "Johns Hopkins",
  "Brown",
  "NYU",
  "UCLA",
  "UCSD",
  "UCSB",
  "UCI",
  "UC Davis",
  "UCR",
  "UCSC",
  "SDSU",
  "UIUC",
  "UMich",
  "Georgia Tech",
  "UT Austin",
  "UW",
  "Wisconsin",
  "Minnesota",
  "Purdue",
  "Maryland",
  "USC",
  "Rice",
  "UNC",
  "UMass",
  "Ohio State",
  "Texas A&M",
  "Boston University",
  "Virginia Tech",
  "Rutgers",
  "Utah",
  "Delaware",
  "Emory",
  "Pittsburgh",
  "NC State",
  "UVA",
  "Iowa State",
];

interface FiltersProps {
  minHIndex: number;
  setMinHIndex: (value: number) => void;
  resultCount: number;
  setResultCount: (value: number) => void;
  universities: string[];
  setUniversities: (value: string[]) => void;
  showAll: boolean;
  setShowAll: (value: boolean) => void;
}

export function Filters({
  minHIndex,
  setMinHIndex,
  resultCount,
  setResultCount,
  universities,
  setUniversities,
  showAll,
  setShowAll,
}: FiltersProps) {
  return (
    <div className="space-y-4">
      <div className="grid gap-4 sm:grid-cols-2">
        <div>
          <Label
            className="text-sm cursor-help"
            title="H-index measures a researcher's productivity and citation impact. An H-index of N means N papers with at least N citations each."
          >
            Minimum H-Index: {minHIndex}
          </Label>
          <Slider
            aria-label="Minimum h-index"
            value={[minHIndex]}
            onValueChange={(v) => setMinHIndex(v[0])}
            min={0}
            max={100}
            step={5}
            className="mt-2"
          />
        </div>
        <div>
          <Label className="text-sm">Results: {resultCount}</Label>
          <Slider
            aria-label="Number of results"
            value={[resultCount]}
            onValueChange={(v) => setResultCount(v[0])}
            min={5}
            max={20}
            step={5}
            className="mt-2"
          />
        </div>
      </div>
      <div className="space-y-2">
        <Label className="text-sm">Universities</Label>
        <div className="flex flex-wrap gap-2">
          {UNIVERSITIES.map((uni) => (
            <button
              key={uni}
              type="button"
              onClick={() => {
                if (universities.includes(uni)) {
                  setUniversities(universities.filter((u) => u !== uni));
                } else {
                  setUniversities([...universities, uni]);
                }
              }}
              className={`px-3 py-1 min-h-11 sm:min-h-0 text-sm rounded-full border transition-colors focus:outline-none focus:ring-2 focus:ring-primary focus:ring-offset-2 ${
                universities.includes(uni)
                  ? "bg-primary text-primary-foreground border-primary"
                  : "bg-background hover:bg-muted border-input"
              }`}
            >
              {uni}
            </button>
          ))}
        </div>
        {universities.length > 0 && (
          <button
            type="button"
            onClick={() => setUniversities([])}
            className="text-xs text-muted-foreground hover:underline"
          >
            Clear all
          </button>
        )}
      </div>
      <label className="flex items-center gap-2 text-sm text-muted-foreground cursor-pointer min-h-11 sm:min-h-0">
        <input
          type="checkbox"
          checked={showAll}
          onChange={(e) => setShowAll(e.target.checked)}
          className="h-4 w-4 accent-primary"
        />
        Include professors who may have moved to another school
      </label>
    </div>
  );
}
