// Run with `npm test` (node --test; Node 23.6+ runs the .ts import directly).
import { test } from "node:test";
import assert from "node:assert/strict";
import {
  getFacultyBadge,
  getMatchColor,
  isWeakMatchSet,
} from "../lib/faculty-utils.ts";

const label = (h, low) => getFacultyBadge(h, low)?.label ?? null;

test("badge tiers have no gaps at the boundaries", () => {
  assert.equal(label(0), "Early career");
  assert.equal(label(29), "Early career");
  assert.equal(label(30), "Mid career");
  assert.equal(label(58), "Mid career"); // was "Rising Junior Faculty"
  assert.equal(label(59), "Mid career");
  assert.equal(label(60), "Senior");
  assert.equal(label(165), "Senior");
});

test("no badge without an h-index or on low-confidence profiles", () => {
  assert.equal(label(null), null);
  assert.equal(label(undefined), null);
  assert.equal(label(80, true), null);
});

test("match colors use the cosine scale", () => {
  assert.match(getMatchColor(0.55), /green/);
  assert.match(getMatchColor(0.45), /yellow/);
  assert.match(getMatchColor(0.3), /slate/);
});

test("weak match set: nonsense queries top out under 0.35, real ones above", () => {
  const set = (top) => [{ similarity: top }, { similarity: top - 0.05 }];
  assert.equal(isWeakMatchSet(set(0.2632)), true); // "asdfqwer zzz" on prod data
  assert.equal(isWeakMatchSet(set(0.3048)), true); // "banana telephone purple"
  assert.equal(isWeakMatchSet(set(0.4464)), false); // weakest real test query
  assert.equal(isWeakMatchSet([]), false); // empty has its own message
});

test("low-confidence profiles: h < 5 and fewer than 10 papers (same rule as the planned DB flag)", async () => {
  const { isLowConfidence } = await import("../lib/faculty-utils.ts");
  assert.equal(isLowConfidence({ h_index: 2, paper_count: 5 }), true); // e.g. stored J. Kolter
  assert.equal(isLowConfidence({ h_index: 0, paper_count: 0 }), true);
  assert.equal(isLowConfidence({ h_index: null, paper_count: null }), true);
  assert.equal(isLowConfidence({ h_index: 4, paper_count: 40 }), false); // real early-career
  assert.equal(isLowConfidence({ h_index: 58, paper_count: 5 }), false);
});
