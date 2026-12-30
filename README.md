# Research Advisor Finder

An AI-powered tool to help PhD applicants discover faculty whose research interests align with theirs.

### Actual Current Dev notes
- Being revised for accuracy
- certain bugs in paper identifiers have been found and are being addressed
- prepping site to be pitched to UCSB for assisting students
- revising open source api keys used for cross validation
- re-checking every faculty member against OpenAlex + ORCID and adding profs who were missing from the department lists (running now, done around Jan 20)

## Live Demo

**Frontend:** https://research-advisor-finder.vercel.app

**Backend:** https://research-advisor-finder-production.up.railway.app

## Cool Features

### Search
- *Semantic Search:* Describe research interests in plain English
- *CV Upload:* Drop your CV and let AI extract your research interests
- *Hybrid Matching:* Combines vector similarity and full-text search
- *Smart Filters:* Filter by h-index, result count, or specific universities
- *Moved Faculty Hidden:* Profs who look like they moved schools are hidden unless you tick the box to include them

### Faculty Profiles
- *Metrics:* H-index, citation counts, paper counts
- *Top Papers:* See each faculty's most-cited work
- *Career Badges:* Early career (h-index < 30), Mid career (30-59), Senior (60+)
- *Research Tags:* Quick view of research areas
- *Check Status:* Shows where we confirmed someone is still at their school and when, e.g. "Confirmed via ORCID · Dec 2026"
- *Profile Links:* Homepage, ORCID, OpenAlex, Semantic Scholar (whichever exist)
- *Report Outdated Info:* Link on every card if something looks wrong

### Compare Mode
- Select up to 3 faculty for side-by-side comparison
- Compare metrics, research areas, and top papers
- Sticky bottom bar for easy access

### Explore Mode
- *Guided Discovery:* For students unsure of their exact interests
- *Paper-Based Exploration:* Browse diverse papers and tell us what catches your eye
- *AI Refinement:* Claude tracks what you like/dislike across multiple rounds
- *Faculty Matching:* Once your direction clarifies, get matched faculty with explanations

### AI Explanations
- Click "Explain Match" on any result
- Claude breaks down the match into Topic Alignment, Paper Relevance, and Research Fit
- Each dimension rated High/Medium/Low

### Resources Page
- *Cold Email Guide:* Template + do's and don'ts
- *Coffee Chat Tips:* How to prep and what to ask
- *Questions for Advisors:* Mentorship, funding, lab culture, outcomes
- *PhD Timeline:* Month-by-month from June to April 15th
- *Red Flags:* Warning signs and how to vet advisors

## Faculty Coverage

**12,400+ faculty** across **12 STEM fields** at **45 US research universities**, plus every department at UCSB. Faculty names come from department pages. Papers and profiles come from OpenAlex, ORCID and Semantic Scholar.

The project started with about 150 faculty from top CS programs and grew from there.

**Fields:** Computer Science, Statistics, Mathematics, Physics, Electrical Engineering, Economics, Biostatistics, Data Science, Computational Biology, Biomedical Engineering, Materials Science, Chemical Engineering

**Universities:** Berkeley, Boston University, Brown, Caltech, CMU, Columbia, Cornell, Delaware, Duke, Georgia Tech, Harvard, Johns Hopkins, Maryland, MIT, Minnesota, Northwestern, NYU, Ohio State, Princeton, Purdue, Rice, Rutgers, SDSU, Stanford, Texas A&M, UC Davis, UC Irvine, UCLA, UC Riverside, UC San Diego, UC Santa Barbara, UC Santa Cruz, UChicago, UIUC, UMass, UMich, UNC, UPenn, USC, UT Austin, Utah, Virginia Tech, UW, Wisconsin, Yale

## Keeping the Data Accurate

Faculty lists go stale fast (people move, retire, or get matched to the wrong paper profile), so nothing on the site is a guarantee. Always double check on the prof's own page before emailing.

A refresh job (`backend/scripts/refresh_faculty.py`) goes through every prof:
1. Finds them in OpenAlex at their school
2. Checks ORCID for where they work now
3. If no ORCID, looks at where their last 3 years of papers were written
4. Saves a status: confirmed, not confirmed, moved, or not verified
5. Replaces their papers with the right ones and deletes duplicate listings

It runs on the free OpenAlex tier ($1/day of credit), so a full pass takes about two weeks.

If something looks wrong, hit "Report outdated info" on the prof's card and I'll fix it.

## Tech Stack

**Frontend:**
- Next.js 16
- React
- Tailwind CSS
- shadcn/ui

**Backend:**
- FastAPI
- PostgreSQL + pgvector
- SQLAlchemy
- slowapi (rate limiting)

**AI/ML:**
- OpenAI Embeddings (text-embedding-3-small)
- Anthropic Claude (explanations + exploration)
- OpenAlex API (faculty + paper data)
- ORCID public API (current school)
- Semantic Scholar API (original faculty data)

**Deployment:**
- Vercel (frontend)
- Railway (backend + database)

## How It Works

### Search Flow
1. User describes research interests (or uploads CV)
2. Query expanded for common abbreviations (LLM → large language models)
3. Converted to vector embedding using OpenAI
4. Hybrid search: pgvector similarity + Postgres full-text, merged with reciprocal rank fusion
5. Results returned with metrics and check status (moved profs left out by default)
6. Claude generates explanations on demand

### Explore Flow
1. User enters broad interest ("I like systems and ML")
2. Backend finds diverse papers matching that interest
3. User reacts to papers ("I like the distributed systems ones, not the theory")
4. Claude extracts preferences and refines the search
5. Repeat 2-4 times until direction clarifies
6. Final faculty matching with personalized explanations

## Local Development

### Prerequisites
- Docker
- Node.js 24 (what CI uses)
- Python 3.11+

### Backend
```bash
cd backend
docker-compose up -d
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

### Tests
```bash
cd backend && pytest -q
cd frontend && node --test "tests/**/*.test.mjs"
```
CI runs these plus lint and `npm run build` on every push.

## Environment Variables

See `.env.example` files in both `backend/` and `frontend/` directories.

### Backend
- `DATABASE_URL` - PostgreSQL connection string
- `OPENAI_API_KEY` - For generating embeddings
- `ANTHROPIC_API_KEY` - For match explanations and explore mode
- `SEMANTIC_SCHOLAR_API_KEY` - For fetching faculty data (optional but recommended)
- `OPENALEX_API_KEY` - For the faculty refresh job (free key from openalex.org)

### Frontend
- `NEXT_PUBLIC_API_URL` - Backend API URL

## API Rate Limits

| Endpoint | Limit |
|----------|-------|
| Search | 30/min |
| Explain | 20/min |
| CV Upload | 10/min |
| Explore Start | 20/min |
| Explore Respond | 40/min |
| Explore Finish | 20/min |

AI calls also have a daily cap (1500/day total, 200/day per IP) so the API bill can't run away.

## License

MIT
