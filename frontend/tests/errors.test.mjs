import { test } from "node:test";
import assert from "node:assert/strict";
import { errorMessage } from "../lib/errors.ts";

const res = (status, body) =>
  new Response(typeof body === "string" ? body : JSON.stringify(body), { status });

test("422 validation errors read as a sentence, not [object Object]", async () => {
  const body = { detail: [{ loc: ["body", "query"], msg: "String should have at most 1000 characters" }] };
  assert.equal(
    await errorMessage(res(422, body), "Search failed"),
    "query: String should have at most 1000 characters",
  );
});

test("429 from the rate limiter explains the wait", async () => {
  const msg = await errorMessage(res(429, { error: "Rate limit exceeded: 30 per 1 minute" }), "Search failed");
  assert.match(msg, /Too many requests/);
});

test("string detail passes through", async () => {
  assert.equal(await errorMessage(res(404, { detail: "Faculty not found" }), "x"), "Faculty not found");
});

test("non-JSON body falls back with the status", async () => {
  assert.equal(await errorMessage(res(502, "<html>Bad Gateway</html>"), "Search failed"), "Search failed (502)");
});
