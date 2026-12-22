// Turn a failed API response into a message a person can act on.
// FastAPI sends `detail` as a string or, for validation errors (422), a list of
// {loc, msg}; slowapi sends 429 as {error: "..."}; proxies may send HTML.
export async function errorMessage(
  res: Response,
  fallback: string,
): Promise<string> {
  if (res.status === 429) {
    return "Too many requests. Please wait a minute and try again.";
  }
  let body: unknown;
  try {
    body = await res.json();
  } catch {
    return `${fallback} (${res.status})`;
  }
  const detail = (body as { detail?: unknown })?.detail;
  if (typeof detail === "string") {
    return detail;
  }
  if (Array.isArray(detail) && detail.length > 0) {
    const first = detail[0] as { loc?: unknown[]; msg?: string };
    const field = first.loc?.[first.loc.length - 1];
    return field ? `${field}: ${first.msg}` : (first.msg ?? fallback);
  }
  return `${fallback} (${res.status})`;
}
