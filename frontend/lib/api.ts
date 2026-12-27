import { errorMessage } from "./errors";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export interface Paper {
  id: number;
  title: string;
  year: number | null;
  venue: string | null;
  citation_count: number | null;
}

export interface Faculty {
  id: number;
  name: string;
  affiliation: string | null;
  h_index: number | null;
  paper_count: number | null;
  semantic_scholar_id: string | null;
  research_tags: string[];
  // from the OpenAlex/ORCID check; null until a row has been checked
  homepage: string | null;
  openalex_id: string | null;
  orcid: string | null;
  status: string | null;
  status_source: string | null;
  status_note: string | null;
  checked_at: string | null;
}

export interface SearchResult {
  faculty: Faculty;
  similarity: number;
  papers: Paper[];
}

export interface BreakdownItem {
  level: string;
  reason: string;
}

export interface ExplanationBreakdown {
  topic_alignment?: BreakdownItem;
  paper_relevance?: BreakdownItem;
  research_fit?: BreakdownItem;
}

export interface ExplanationResponse {
  explanation: string;
  breakdown?: ExplanationBreakdown;
}

export async function searchFaculty(
  query: string,
  limit: number = 10,
  minHIndex: number = 0,
  universities: string[] = [],
  showAll: boolean = false,
): Promise<SearchResult[]> {
  const response = await fetch(`${API_URL}/api/search/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      query,
      limit,
      min_h_index: minHIndex,
      universities: universities.length > 0 ? universities : null,
      show_all: showAll,
    }),
  });

  if (!response.ok) {
    throw new Error(await errorMessage(response, "Search failed"));
  }

  return response.json();
}

export async function getExplanation(
  interests: string,
  facultyId: number,
): Promise<ExplanationResponse> {
  const response = await fetch(`${API_URL}/api/search/explain`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      interests,
      faculty_id: facultyId,
    }),
  });

  if (!response.ok) {
    throw new Error(await errorMessage(response, "Explanation failed"));
  }

  return response.json();
}

export interface CVUploadResponse {
  extracted_interests: string;
  results: SearchResult[];
}

export interface CVUploadParams {
  file: File;
  limit?: number;
  minHIndex?: number;
  universities?: string[];
  showAll?: boolean;
}

export async function uploadCV(
  params: CVUploadParams,
): Promise<CVUploadResponse> {
  const formData = new FormData();
  formData.append("file", params.file);

  const queryParams = new URLSearchParams();
  if (params.limit) queryParams.append("limit", params.limit.toString());
  if (params.minHIndex)
    queryParams.append("min_h_index", params.minHIndex.toString());
  if (params.universities) {
    params.universities.forEach((u) => queryParams.append("universities", u));
  }
  if (params.showAll) queryParams.append("show_all", "true");

  const url = `${API_URL}/api/upload/cv?${queryParams.toString()}`;

  const response = await fetch(url, {
    method: "POST",
    body: formData,
  });

  if (!response.ok) {
    throw new Error(await errorMessage(response, "Failed to upload CV"));
  }

  return response.json();
}

export interface ExplorePaper {
  id: number;
  title: string;
  abstract: string | null;
  year: number | null;
  venue: string | null;
  faculty_name: string | null;
}

export interface ExploreStartResponse {
  session_id: string;
  papers: ExplorePaper[];
  prompt: string;
}

export interface ExploreRespondResponse {
  papers: ExplorePaper[];
  prompt: string;
  is_ready: boolean;
}

export interface FacultyMatch {
  faculty: Faculty;
  similarity: number;
  explanation: string;
  key_paper: string | null;
}

export interface ExploreFinishResponse {
  direction_summary: string;
  direction_description: string;
  faculty_matches: FacultyMatch[];
}

export async function startExploration(
  initialInterest: string,
): Promise<ExploreStartResponse> {
  const response = await fetch(`${API_URL}/api/explore/start`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ initial_interest: initialInterest }),
  });

  if (!response.ok) {
    throw new Error(
      await errorMessage(response, "Failed to start exploration"),
    );
  }

  return response.json();
}

export async function respondToExploration(
  sessionId: string,
  response: string,
): Promise<ExploreRespondResponse> {
  const res = await fetch(`${API_URL}/api/explore/respond`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ session_id: sessionId, response }),
  });

  if (!res.ok) {
    throw new Error(await errorMessage(res, "Failed to process response"));
  }

  return res.json();
}

export async function finishExploration(
  sessionId: string,
): Promise<ExploreFinishResponse> {
  const response = await fetch(`${API_URL}/api/explore/finish`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ session_id: sessionId }),
  });

  if (!response.ok) {
    throw new Error(
      await errorMessage(response, "Failed to finish exploration"),
    );
  }

  return response.json();
}
